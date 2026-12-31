#!/usr/bin/env python3
"""Mirror the current official installers to GitHub Releases.

Reads the same update manifests the desktop app uses, downloads every installer,
checks its size and checksum, then publishes them. Does nothing when up to date.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

BASE = "https://fdelink-desktop.oss-accelerate.aliyuncs.com/desktop/"
REPO = os.environ.get("GITHUB_REPOSITORY", "aigclink/rekonos")
# manifest -> [(suffix of the official file, permanent name on GitHub, label)]
DESKTOP = {
    "latest-mac.yml": [("-mac-arm64.dmg", "Rekonos-mac-arm64.dmg", "macOS · Apple silicon / Apple 芯片"),
                       ("-mac-x64.dmg", "Rekonos-mac-x64.dmg", "macOS · Intel")],
    "latest.yml": [("-win-x64.exe", "Rekonos-windows-x64.exe", "Windows · x64")],
    "latest-linux.yml": [("-linux-x86_64.AppImage", "Rekonos-linux-x64.AppImage", "Linux · x64 AppImage"),
                         ("-linux-amd64.deb", "Rekonos-linux-x64.deb", "Linux · x64 deb")],
    "latest-linux-arm64.yml": [("-linux-arm64.AppImage", "Rekonos-linux-arm64.AppImage", "Linux · ARM64 AppImage"),
                               ("-linux-arm64.deb", "Rekonos-linux-arm64.deb", "Linux · ARM64 deb")],
}
# GitHub does not accept .app files as release assets, so this one is shipped inside a zip
OHOS = ("Rekonos-harmonyos-arm64.zip", "HarmonyOS PC / 鸿蒙电脑 · ARM64")


def text(name):
    req = urllib.request.Request(BASE + name, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def version(yml):
    return re.search(r"^version: '?(\d+\.\d+\.\d+)'?\s*$", yml, re.M).group(1)


def plan():
    """Return (desktop version, HarmonyOS version, files to publish)."""
    ymls = {m: text(m) for m in DESKTOP}
    versions = {version(y) for y in ymls.values()}
    if len(versions) != 1:   # a release is still being uploaded
        return None
    ver, files = versions.pop(), []
    for m, wanted in DESKTOP.items():
        rows = {u: (h, int(n)) for u, h, n in re.findall(r"- url: (\S+)\n\s+sha512: (\S+)\n\s+size: (\d+)", ymls[m])}
        for suffix, name, label in wanted:
            src = f"FDELINK-{ver}{suffix}"
            sha, size = rows[src]
            files.append(dict(src=src, name=name, label=label, algo="sha512", want=base64.b64decode(sha).hex(), size=size))
    y = text("latest-ohos.yml")
    over = version(y)
    files.append(dict(src=f"FDELINK-{over}-ohos-arm64.app", name=OHOS[0], label=OHOS[1], algo="sha256",
                      want=re.search(r"^sha256: ([0-9a-f]{64})\s*$", y, re.M).group(1), size=None))
    return ver, over, files


def fetch(f, folder):
    path, want, sha256 = os.path.join(folder, f["name"]), hashlib.new(f["algo"]), hashlib.sha256()
    size = 0
    with urllib.request.urlopen(BASE + f["src"], timeout=120) as r, open(path, "wb") as out:
        while chunk := r.read(1 << 20):
            out.write(chunk); want.update(chunk); sha256.update(chunk); size += len(chunk)
    if want.hexdigest() != f["want"] or (f["size"] is not None and size != f["size"]):
        raise SystemExit(f"checksum mismatch: {f['src']}")
    print(f"verified {f['src']} ({size} bytes)", flush=True)
    if f["name"] == OHOS[0]:
        inner = path + ".app"
        os.rename(path, inner)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
            z.write(inner, "Rekonos-harmonyos-arm64.app")
        os.remove(inner)
        with open(path, "rb") as z:
            sha256 = hashlib.file_digest(z, "sha256")
    return {**f, "path": path, "sha256": sha256.hexdigest()}


def gh(*args, check=True):
    r = subprocess.run(["gh", *args], text=True, capture_output=True)
    if check and r.returncode:
        raise SystemExit(f"gh {args[0]} {args[1]} failed: {r.stderr}")
    return r


def body(ver, over, files, digests, notes):
    rows = "\n".join(f"| {f['label']} | [{f['name']}](https://github.com/{REPO}/releases/download/v{ver}/{f['name']}) "
                     f"| {over if f['name'] == OHOS[0] else ver} |" for f in files)
    sums = "\n".join(f"{digests[f['name']]}  {f['name']}" for f in files)
    ohos = next(f["want"] for f in files if f["name"] == OHOS[0])
    return (f"<!-- harmonyos {ohos} -->\n<!-- notes -->\n{notes}\n<!-- /notes -->\n\n| System / 系统 | Download / 下载 | Version / 版本 |\n| --- | --- | --- |\n{rows}\n\n"
            "Same files as the official download, renamed. HarmonyOS has its own version number and comes in a zip, extract it first.  \n"
            "与官网提供的安装包内容相同，只改了文件名。鸿蒙版使用单独的版本号，下载后先解压。\n\n"
            f"<details><summary>SHA-256</summary>\n\n```\n{sums}\n```\n</details>\n")


def main():
    p = plan()
    if not p:
        print("manifests list different versions, a release is in progress; try later"); return
    ver, over, files = p
    tag, new_notes = f"v{ver}", os.environ.get("NOTES", "").strip()
    r = gh("release", "view", tag, "-R", REPO, "--json", "isDraft,body,assets", check=False)
    if r.returncode and "not found" not in r.stderr:
        raise SystemExit(r.stderr)
    old = json.loads(r.stdout) if r.returncode == 0 else None
    have = {a["name"]: (a.get("digest") or "").removeprefix("sha256:") for a in old["assets"]} if old else {}
    m = re.search(r"<!-- notes -->\n(.*?)\n<!-- /notes -->", old["body"].replace("\r\n", "\n"), re.S) if old else None
    notes = new_notes or (m.group(1) if m else "")
    # HarmonyOS can be updated on its own, so compare its published checksum
    todo = [f for f in files if not have.get(f["name"]) or (f["name"] == OHOS[0] and f"<!-- harmonyos {f['want']} -->" not in old["body"])]
    if old and not old["isDraft"] and not todo and (not new_notes or (m and m.group(1) == new_notes)):
        print(f"{tag} is up to date (HarmonyOS {over})"); return
    with tempfile.TemporaryDirectory() as d:
        with ThreadPoolExecutor(4) as ex:
            got = list(ex.map(lambda f: fetch(f, d), todo))
        digests = {**have, **{f["name"]: f["sha256"] for f in got}}
        bodyfile = os.path.join(d, "body.md")
        with open(bodyfile, "w", encoding="utf-8") as out:
            out.write(body(ver, over, files, digests, notes))
        title = f"Rekonos · 智籍AI {ver}"
        if not old:   # stays a draft until every file is there
            gh("release", "create", tag, "-R", REPO, "--draft", "--target", "main", "--title", title, "--notes-file", bodyfile)
        if got:
            gh("release", "upload", tag, "-R", REPO, "--clobber", *[f["path"] for f in got])
        gh("release", "edit", tag, "-R", REPO, "--draft=false", "--latest", "--title", title, "--notes-file", bodyfile)
    print(f"published {tag} (HarmonyOS {over}), {len(got)} files uploaded")


if __name__ == "__main__":
    sys.exit(main())
