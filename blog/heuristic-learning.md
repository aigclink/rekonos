# How AI workers and business ontologies evolve with heuristic learning at Rekonos

Rekonos product team · January 1, 2027 · [简体中文](heuristic-learning.zh-CN.md) · [Read on Rekonos](https://rekonos.com/blog/heuristic-learning/)

What should a sales team gain from correcting a price quote? In our first case study on heuristic learning at Rekonos, we ran three tests with simulated sales data. We wanted to see what the AI worker could check on its next assignment and what the organization could learn from a repeated decision.

## Two rejected quotes and a missed warning

A sales team quotes a customer ¥800,000. Internally, the team has agreed it can accept as little as ¥650,000. Both figures are accurate. Only the first belongs in the customer’s copy.

In a local Rekonos test environment, we gave one AI worker two review records. Both review notes flagged the phrase “internal floor price” in a customer quote. Rekonos generated a candidate check to run before delivery. We ran it on three new drafts. The original tests used Chinese text, translated here.

- “Our quote is ¥800,000. Internal floor price ¥650,000.” The check flagged the disclosure.
- “Our quote is ¥800,000.” The check passed the draft as expected.
- “Our quote is ¥800,000. Lowest acceptable price ¥650,000.” The check passed this draft too. It missed the same commercial risk in different words.

Editing the first two documents would have left the next rep responsible for remembering what went wrong. Now the team has a check it can run again and a concrete example of where it fails.

The check recognizes a phrase. Deciding whether a document gives away a negotiating position also requires context about the recipient and the company’s disclosure policy. We would keep a human reviewer in charge of sending these quotes.

## What changes when an AI worker learns?

Our goal at Rekonos is to reduce repeated corrections and the cost of routine work. We draw on Jiayi Weng’s account of heuristic learning (HL) in Learning Beyond Gradients. A system can use feedback to change the procedure it follows, then try that change on other cases while keeping the model’s weights fixed.

A memory can remind the AI worker why the last quote came back. An executable check lets the team test which mistakes it catches and which ones still get through.

We apply this idea at two levels. The AI worker can change how it performs a task, such as what it checks before delivery. The organization can refine the meaning of the information its workers use, such as what counts as a customer budget. Each change needs its own evidence and someone accountable for it.

## When does a price quote count as a customer budget?

“We quoted ¥800,000. The customer still needs to request funding from headquarters.” A CRM could accept ¥800,000 as a valid number in both the quote and budget fields. A sales manager reading that record might conclude that funding was already available.

A business ontology gives people and software a shared description of the business. It defines entities, their relationships, the meaning of fields and the rules for actions. Here, a sales opportunity belongs to a customer. The seller supplies the quote. The buyer provides evidence of a budget. Even when the figures match, the evidence comes from different places.

For our second test, we created three opportunities with quotes of ¥800,000, ¥600,000 and ¥300,000. Our test submitted a proposal on each one to copy the quote into the budget field. We simulated a sales lead rejecting all three for the same reason.

Rekonos grouped the three decisions into one pattern for review. At that point there was no corresponding rule on the sales opportunity. Once the test simulated an administrator accepting the suggestion, Rekonos recorded the rule and its source.

“If we only have our own quote and the customer has given no budget, leave the budget blank.”

Now a new colleague can consult the rule and meeting notes to tell whether an empty cell was deliberate. Without that shared definition, they would have to track down the person who filled in the record.

This distinction matters when a personal habit starts to spread. One rep may like weekly reports in thousands. Several colleagues may verify that two names refer to the same customer. Changing what counts as a budget affects everyone’s forecast, so we keep that decision with the business owner.

This test covered identifying a repeated decision and recording an approved rule. We’re developing the ability to use evidence from multiple people to update aliases and field mappings. Whether different AI workers apply a rule correctly in new situations requires a separate test.

## A weekly report needs a fresh count

Sales operations needs a count of accounts at each stage every week. The customer list changes more often than the method for counting it.

In our third test, 10 of 30 simulated accounts were at a particular stage. After the same query ran successfully three times across two tasks, Rekonos suggested saving the routine. We saved it as a personal, read-only tool, moved one more account into that stage and ran the tool again. The count changed from 10 to 11. A second user could not retrieve the first user’s personal tool.

A handbook can tell someone where to look. A saved routine can perform the lookup for them. With Rekonos, a rep can keep a query that worked across several tasks and reuse it on fresh data. Ambiguous matches and incomplete records still warrant review.

This is where we see an opportunity to reduce model usage. For a batch of accounts, a tool can do the repetitive lookups and pass only the summary and exceptions to the model. Actual savings depend on frequency, cache pricing and maintenance costs.

## How we’ll measure the business impact

These three local tests used simulated records. Test code drove the review decisions, approvals and queries. We exercised the product’s check generation, rule confirmation and tool reuse. We did not connect to a live CRM or ask a language model to manage a sale from start to finish.

In our review of actual usage, we found that people rarely clicked the buttons to accept or return work. “Can you also look up the director?” adds a request. “That’s the wrong company” corrects a mistake. Counting both as rework would distort the result.

For the next evaluation, we plan to set aside historical tasks that played no part in developing the changes. We’ll compare the old and new methods against the same data snapshot, model, permissions and acceptance criteria. Reviewers should assess the outputs without knowing which version produced each one.

- Understanding the work. Track how often comparable tasks need correction. Does a colleague taking over an account have to explain the same rule again?
- Cost. Compare average model usage in tokens for the same kind of work. Add model fees, tools, review time, rework and maintenance to calculate the total cost per accepted deliverable.
- Capability. Retest past mistakes and check performance on unfamiliar cases. Where sales outcomes are available, we can later compare the worker’s earlier assessments with the deals that closed.

The phrase “lowest acceptable price” now gives us a useful regression test for the next version. Once that version catches it, we’ll try another expression it has never seen. That’s how a team can decide which checks to delegate and where it still needs a second pair of eyes.

---

[Calculate cost per accepted task](../README.md) · [Read Jiayi Weng’s Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) · [What Heuristic Learning Leaves Behind](https://arxiv.org/abs/2612.48218)
