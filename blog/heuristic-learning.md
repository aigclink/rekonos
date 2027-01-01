# How heuristic learning changes AI workers and business ontologies at Rekonos

Rekonos product team · January 1, 2027 · [简体中文](heuristic-learning.zh-CN.md) · [Read on Rekonos](https://rekonos.com/blog/heuristic-learning/)

The engineer says the machine is fixed. Support is waiting for the customer to sign off. Finance wants to know whether it can issue an invoice. All three are looking at the same work order. After six months on the job, what should an AI worker know that it missed on day one?

## One work order, three meanings of “done”

Consider a fictional repair job. On Friday afternoon, an engineer posts a short update. “Replaced the bearing on line two. Test run went well.” An AI meeting assistant records the repair as complete. A project assistant copies that into the weekly report. Customer support prepares to close the ticket.

A colleague who knows the account steps in. “Hold on. The line is running again, but the customer hasn’t signed the acceptance form.”

Correcting the report fixes Friday’s problem. Next week a different machine could fail, and someone else would have to catch the same mistake. An experienced colleague might make two lasting changes. Add “check for customer sign-off” to the handover checklist. Then ask the owner of the work order system to record the repair date and the acceptance date separately.

The checklist changes what the next person does. The two dates let everyone describe progress accurately. At Rekonos, we work on both kinds of improvement.

- An AI worker can change its method. Before reporting that a job is complete, it can look for evidence of the particular outcome someone asked about.
- A business ontology can evolve as the organization refines its definitions. Repair, acceptance and settlement become distinct events, each with its own evidence and someone authorized to confirm it.

Bring those two changes together and a much more useful answer becomes possible. “The equipment is running. Customer acceptance is still pending. Engineering can leave the site. Support needs to follow up for a signature.”

That is the outcome we want. Below, we distinguish illustrative workplace scenarios from behavior we have tested in Rekonos and capabilities still in development.

## How feedback changes the next assignment

A heuristic is a practical rule of thumb that works under certain conditions. Checking for an acceptance form can prevent a premature ticket closure. The same check could hold up an internal test that never required a customer signature. Learning when a rule applies matters as much as learning the rule.

We use heuristic learning (HL) in the sense discussed by Jiayi Weng in Learning Beyond Gradients. An AI system can inspect how a task went, use feedback to modify a procedure, a check or a decision rule, and test the change on other tasks. The underlying model’s weights can stay fixed throughout.

Companies have long maintained manuals, approval processes and automation scripts. The interesting question is who notices which instruction needs to change and how the team finds out whether the change broke something that used to work.

Take a meeting transcript. “We’re aiming for Friday for the first draft. I’ll confirm this afternoon.” The minutes list Friday as a firm deadline. You change that to “Target Friday, pending confirmation.”

That edit can have three different lives. In the current conversation, it fixes one set of minutes. As a saved preference, it reminds the assistant to pay attention to tentative dates. As a check on future deliverables, it gives the team something it can test against other meetings.

- “We’ll deliver by Friday.” A firm commitment should keep its deadline.
- “We’re hoping for Friday.” A target date should retain the uncertainty.
- “Last week we said Friday. Today we moved it to Monday.” The assistant must also identify which decision is current.

A new rule that labels every date tentative would pass the original example and create extra work everywhere else. This is why we separate the cases that prompted a change from the cases that test it.

When an AI worker in Rekonos has enough evaluation tasks, we can run the same cases with its current method and a proposed change. We compare the two outputs case by case. Which mistakes disappeared? Which previously correct answers got worse? We also check whether the worker actually used the new check. A slightly higher score tells us little about a check that never ran.

## Which feedback should carry forward?

When we reviewed platform usage, we found that people rarely went out of their way to click Accept or Return. Much of the useful evidence was in what they said next.

Consider three replies an office manager might send after receiving meeting notes. All three ask the assistant to do more work. They mean quite different things.

- “Could you also list who owns each action?” This could be an additional request. If it comes up after every meeting, including owners by default might be useful.
- “You’ve got the wrong owner. Chen agreed to do that.” This corrects a fact. Check the speaker and the name. Making Chen the default owner of future tasks would turn a correction into a new error.
- “This copy goes to a partner. Please remove the internal discussion.” The audience matters. The project team may still need that discussion in its own copy.

In Rekonos, someone authorized to train an AI worker can turn an explicit standing request into part of the worker’s instructions. The training history records what changed and which feedback prompted it. A one-off edit can stay with the document. A personal preference and an instruction shared by everyone using a worker have different scopes.

We’re developing ways to identify patterns across follow-up questions, document edits and subsequent actions. Behavioral evidence needs careful interpretation. Silence might mean the user was satisfied. It might also mean they downloaded the file and spent twenty minutes fixing it. If the platform cannot observe those edits, the evaluation has to leave that question open.

## How a worker learns to check before saying “done”

Few things undermine confidence faster than opening a file that an assistant says it just updated and seeing the old contents.

We distinguish three outcomes. The platform can verify the expected change. It can check but finds no evidence of the change. Or it has no way to check, perhaps because the file sits in a system it cannot access.

In a test of the current behavior, the same person assigned work to the same AI worker. Twice within 30 days, the worker reported success and the expected change was missing on inspection. Rekonos then added a reminder to subsequent assignments to check the result before reporting back. Cases that the platform could not verify did not count toward the two.

The reminder applied only to that person’s work with that AI worker. It appeared in the worker’s record of recent improvements only after a later check confirmed a successful result. That tells us the reminder was in place when a verification succeeded. To establish whether it reduces errors over time, we still need to measure subsequent deliveries.

Think back to the repair ticket. Drafting the closing notice, sending it and receiving a signed acceptance form are three separate events. A system that can verify only the first should leave the other two open.

## When a team of AI workers can skip a step

An editorial team uses three AI workers to gather material, prepare an illustration and write a story. That sequence makes sense for a new article. Today, the editor simply asks for a shorter headline. Producing another illustration makes the editor wait for work the reader may never see.

How would you decide which step to drop? In a Rekonos team workflow test, we made illustration the candidate. Before each assignment the system recorded a judgment that the image might be unnecessary. It still ran the step. Afterward it checked whether the final piece had actually used the result.

After three consecutive runs where the image was judged unnecessary and went unused, the system could skip it on the fourth request if it again judged that no image was needed. Using the image even once during the observation period reset the count. A second editor assigning the same job kept the original workflow.

Two limits matter. Human approvals, review steps and final delivery stay in place. If a job fails or comes back for revision after a step is skipped, the workflow restores the step. The failure alone cannot establish causation. Restoring the step limits exposure while the team investigates.

This test supplied controlled judgments about what was needed and used. It checked when the workflow changes and when it recovers. How reliably an AI can tell whether an illustration helped a real editor is a separate evaluation.

## Turning repeated lookups into a reusable tool

Suppose procurement prepares a weekly report on late deliveries. Someone pulls the purchase orders, looks up warehouse receipts, reconciles quantities by order line and lists the items that are overdue and still short. The procurement lead may only need the last few rows.

Asking a model to reconstruct that process every week can make it read the entire order book and receipt history repeatedly. Once the team has agreed on order identifiers, unit conversions and cutoff times, a small program can do much of the reconciliation. The model can concentrate on explaining the exceptions, such as a supplier splitting a delivery and a warehouse logging one shipment as two receipts.

The distinction between saving an answer and saving a method is crucial here. Ten suppliers were late last week. One delivered this morning. A perfectly accurate answer from yesterday would mislead the team today.

We tested that distinction with 30 simulated customer records. Initially, 10 were at a particular stage. After the same query ran successfully three times across two tasks, Rekonos suggested saving the routine. We saved it as a personal, read-only tool and moved one more record into that stage. The same tool now returned 11. A second test user could not retrieve the first user’s tool.

Three successful runs triggered a suggestion to save the routine. They tell us little about how it handles a longer list. A query that reads only the first page can run perfectly and still return the wrong count. That is why successful execution and correct results need separate tests.

Rekonos can already retain working read-only routines. We’re developing ways to find worthwhile repetitions in longer sequences of actions and validate the resulting tools against past requests. For a job that takes just one lookup, building and maintaining a new tool may cost more than the work it saves.

## How a business ontology grows out of everyday work

The warehouse says the goods arrived. Procurement says inspection is incomplete. Finance says payment is on hold. If each system has one field labeled “Complete,” even a capable model will struggle to use that word consistently.

A business ontology gives people and software a shared definition of the things an organization manages. It describes their relationships, the evidence behind each status and who can take which actions. One purchase order can have several deliveries. Only some units in a delivery may pass inspection.

Consider an order for 100 units. The warehouse received 80. Quality control cleared 75 and held five for another inspection. Procurement asks how many are missing. The answer is 20. Production asks how many it can use. Under this example’s release policy, the answer is 75. Finance asks how much it can pay. That requires the contract terms and unit price.

Where do these distinctions come from? In Rekonos, several kinds of evidence can bring a gap to someone’s attention.

- Repeated searches with no match. The platform can surface terms that keep coming up without a match in business records. The owner can determine whether the term is a nickname, a missing document or something the company has never recorded.
- Repeated decisions. When the same kind of action is repeatedly rejected for similar reasons, the system can present the pattern for review. A business owner can adopt it or explain why those decisions were exceptions.
- Conflicting records. If a receipt points to no known purchase order, check the original identifier and the relationship between records. Another instruction to the model will do little to repair a missing row.

We ran a rule confirmation test with three simulated sales opportunities. The quotes were ¥800,000, ¥600,000 and ¥300,000. Test code proposed copying each quote into the buyer’s budget field. A simulated reviewer rejected all three for the same reason. “If we only have our own quote and the customer has given no budget, leave the budget blank.”

Rekonos grouped those decisions into one pattern for review. Before acceptance there was no corresponding formal rule on sales opportunities. After a simulated administrator accepted the suggestion, Rekonos recorded the rule and its source. A new colleague can now consult the rule and the original meeting notes to tell whether someone missed a field or left it empty on purpose.

That test covered the path from repeated decisions to an approved rule. Automatically adding aliases and field mappings verified by multiple people to the organization’s ontology is still in development. Several people might use “Chen’s account” to refer to a supplier, a contact or a colleague’s portfolio. Frequency alone cannot tell us whether they mean the same thing.

## How to tell whether a new rule broke an old skill

We gave one AI worker two simulated review records. Both flagged the phrase “internal floor price” in a customer quote. The system generated a check that could run before delivery. We tested it separately on three drafts, translated here from Chinese.

- “Our quote is ¥800,000. Internal floor price ¥650,000.” The check flagged the disclosure.
- “Our quote is ¥800,000.” The check passed the draft as expected.
- “Our quote is ¥800,000. Lowest acceptable price ¥650,000.” The check passed this draft too. It missed the same commercial risk in different words.

The check learned to recognize a particular phrase. Understanding whether a document reveals a negotiating position also requires the audience, the context and the company’s disclosure policy. The team has gained a useful check and a reason to keep a human in charge of external review.

We want three groups of examples when evaluating a change. Past mistakes with human corrections tell us whether old errors recur. Tasks that used to go well reveal damage to existing capabilities. Cases withheld from the improvement process tell us whether the new method transfers to unfamiliar work.

Rekonos already supports comparing alternative methods on evaluation tasks. Teams can also review changes to business definitions and roll back to an earlier version. For query tools, we’re adding another layer of validation. We want to retain the necessary results from the original lookup so both methods can be tested against the same information. Otherwise, a count of 11 today and 10 yesterday might just mean the records changed.

Replaying a request to create an order should compare the proposed entries without placing another order. Rolling back a rule changes future behavior. A message already sent or an incorrect record already written to a customer system still needs separate attention.

## What should a company measure after several months?

A team with good manuals, shared templates and automation scripts can keep using them. To judge the value of Rekonos, count how much follow-up people still have to do between spotting an error and getting the next delivery right.

A project manager might previously have had to catch a mistake in meeting notes, edit a template, notify everyone and check again the next week. With Rekonos, the correction can stay in the AI worker’s training history, a stable query can become a tool, and a decision that affects multiple roles can go to the business owner. Each change leaves something the team can examine separately.

We use three questions to guide that evaluation.

- Does the worker understand the job better? Compare rework caused by factual errors, omissions and misuse of rules on comparable tasks. Record changes in requirements separately. A necessary clarification, such as which of two suppliers with similar names to use, still has value.
- Does the work cost less? Compare how much content the model processes, measured in tokens, for the same workload. Then check the actual bill. Tool fees, cache pricing, review time, rework and maintenance all affect the result.
- Can the worker handle harder decisions? Retest corrected examples and assess performance on new cases. Where outcomes are available, compare earlier judgments with what happened later. For example, did projects flagged as likely to slip actually miss their deadlines? How many late projects did the assistant miss? If an alert prompted someone to intervene, record that too.

Consider a hypothetical cost comparison. Two teams each deliver 100 accepted reports. The old workflow costs ¥600 in model and tool charges and ¥400 in review and rework, or ¥10 per accepted report. With the new workflow, usage charges fall to ¥300, review and rework rise to ¥600, and maintenance adds ¥200. Each accepted report now costs ¥11. Looking at usage charges alone would reverse the conclusion.

Our three tests on quotes, budgets and customer counts used simulated data. The editorial and verification examples used controlled workflow tests. Repairs, purchasing and meeting notes illustrate business decisions. The cost figures are hypothetical. These examples explain how the mechanisms work. Estimating savings for a particular company requires its own evidence.

Return to the work order a few months later. The colleague who used to remind everyone to wait for sign-off is on leave. A new hire can still find out when the equipment was fixed, whose signature is missing and whom to contact next. When the customer signs, the answer changes with the record. That is the kind of experience a company should be able to keep.

---

[Calculate cost per accepted task](../README.md) · [Read Jiayi Weng’s Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) · [What Heuristic Learning Leaves Behind](https://arxiv.org/abs/2612.48218)
