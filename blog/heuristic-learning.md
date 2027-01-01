# You taught the AI once. Does the next person have to teach it again?

Rekonos product team · January 1, 2027 · [简体中文](heuristic-learning.zh-CN.md) · [Read on Rekonos](https://rekonos.com/blog/heuristic-learning/)

You caught a quote filed as a budget. Can the next rep avoid the same mistake? Here’s how Rekonos applies heuristic learning to everyday work.

## The $80,000 that almost made the forecast

Imagine a sales rep, Maya, wrapping up a call. “We quoted Greenfield $80,000. They’re waiting for head office to approve a budget. We’ll talk again next Wednesday.”

The AI drafts a tidy meeting summary. In the row it has prepared for the CRM, Maya spots a problem. Under “Customer budget” it says $80,000.

By Monday, the sales team could be forecasting against money the customer never said it had.

Maya clears the cell and explains why. “Put our price under Quote. Only enter a budget when the customer gives us a figure. Otherwise leave it blank.”

If the next rep gets only the corrected spreadsheet, they’ll see an empty cell. They won’t know whether Maya left it blank on purpose or forgot to fill it in.

## What changes on the next call?

Without Rekonos, the team can put Maya’s correction in a handbook. Someone still has to update the prompt, tell the team which version to use and check that everyone switched. One person copying a template from an old chat can bring the mistake back.

With Rekonos, Maya can correct the AI worker while reviewing its work. Her preference for seeing the weekly report in thousands can stay personal. The person responsible for training the worker can make the distinction between a quote and a budget part of its shared instructions. Colleagues authorized to use that worker can then use the same rule.

Try it with a different customer. “We quoted $60,000. The buyer said they have a budget of $45,000 this year.” A worker that learned the lesson should enter both figures in the right places and point to the words that support each one.

That’s how we think about heuristic learning (HL) at Rekonos. A correction or a successful piece of work gives an AI worker a better way to handle a task. A different task tests whether the lesson holds up. The worker can improve even when the underlying model stays the same.

## What should a new colleague inherit?

Maya goes on leave. Sam takes over the account and needs to send a quote. Two entries come up in the CRM, Greenfield Holdings and Greenfield East. Which name belongs on the document?

When Maya says “Greenfield,” she usually means the regional office. Finance uses the same shorthand for the parent company that signs the contracts. Turning Maya’s habit into a company-wide rule could put the wrong name on a quote.

This is where an organizational ontology helps. Think of it as a shared guide to the things your company works with, how they relate and what each field means. Rekonos can record business entities, aliases, fields and relationships. Once the team records how the two Greenfield companies are related, sales, finance and their AI workers have a common reference.

Here’s what a good handover would look like. Sam can use the team’s pricing rule without reading Maya’s private conversations. If the notes leave the recipient unclear, the worker still asks, “Should I address this quote to Greenfield Holdings or Greenfield East?”

One less question about where the budget goes. One timely question about who signs. Both count as progress.

## Which parts of the job should get faster?

After a trade show, the team comes back with a list of companies. Someone has to look up legal names, check existing accounts and flag possible duplicates. Even if a rep did this last week, they may have to walk an AI through the same steps again.

Rekonos can save a read-only routine that an AI worker has used successfully several times. The next time that rep brings in a list, the worker can reuse the method and look up fresh records. Last month’s customer data may be stale. The way to check it can still be useful.

To see whether that saves money, compare two lists of similar size and difficulty. What did each verified account cost? How much time did a person spend checking the results? Did two companies get merged by mistake? A faster first draft is a poor bargain if someone spends another half hour untangling the records.

## What we’re testing next

Today, saved personal routines stay with the individual. Teams can share instructions that a worker’s trainer has approved. We’re testing how repeated corrections from several people could suggest an alias for the organization’s shared vocabulary. We’re also exploring how to replay past tasks to catch regressions before adopting a new routine. Existing permissions and approvals still apply to changes in the CRM.

There’s a simple way to see what your team has learned. Take a set of notes that once came back for correction. Change the customer and the amounts. Ask a colleague who missed the original meeting to run it through the same AI worker.

Can they get both figures right without calling Maya? Now hand them another set of notes where the buyer never mentioned a budget.

This time, the best evidence of progress might be an empty cell.

---

[Calculate cost per accepted task](../README.md) · [Read Jiayi Weng’s Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)
