# How heuristic learning changes AI workers and business ontologies at Rekonos

Rekonos product team · January 1, 2027 · [简体中文](heuristic-learning.zh-CN.md) · [Read on Rekonos](https://rekonos.com/blog/heuristic-learning/)

Engineering says the repair is done. Support is waiting for a signature. Follow one work order to see how an AI worker and a business ontology can evolve.

<a id="chapters"></a>

**Chapters**

1. [One work order, three meanings of “done”](#ch1)
2. [How feedback changes the next assignment](#ch2)
3. [Which feedback should carry forward?](#ch3)
4. [How a worker learns to check before saying “done”](#ch4)
5. [When a team of AI workers can skip a step](#ch5)
6. [Turning repeated lookups into a reusable tool](#ch6)
7. [How a business ontology grows out of everyday work](#ch7)
8. [How to tell whether a new rule broke an old skill](#ch8)
9. [What should a company measure after several months?](#ch9)
10. [Starting with one assignment in your own company](#ch10)
11. [What stays when the people, model and rules change?](#ch11)

<a id="ch1"></a>

## One work order, three meanings of “done”

Choose a path through this guide. Chapters 1–3 trace how feedback becomes experience. Chapters 4–6 cover verification, teamwork and reusable tools. Chapter 7 explores business ontologies. For evaluation and cost, start at chapter 8. For a pilot with your team, start at chapter 10.

Consider a fictional repair job. On Friday afternoon, an engineer posts a short update. “Replaced the bearing on line two. Test run went well.” An AI meeting assistant records the repair as complete. A project assistant copies that into the weekly report. Customer support prepares to close the ticket.

A colleague who knows the account steps in. “Hold on. The line is running again, but the customer hasn’t signed the acceptance form.”

![An engineer checks the machine. The repair box is ticked, while customer acceptance is still blank.](assets/heuristic-learning/work-order.webp)

*Figure 1. Illustration of a repair ticket. A test run confirms that the machine works. Acceptance and billing each need their own evidence.*

Correcting the report fixes Friday’s problem. Next week a different machine could fail, and someone else would have to catch the same mistake. An experienced colleague might make two lasting changes. Add “check for customer sign-off” to the handover checklist. Then ask the owner of the work order system to record the repair date and the acceptance date separately.

The checklist changes what the next person does. The two dates let everyone describe progress accurately. At Rekonos, we work on both kinds of improvement.

- An AI worker can change its method. Before reporting that a job is complete, it can look for evidence of the particular outcome someone asked about.
- A business ontology can evolve as the organization refines its definitions. Repair, acceptance and settlement become distinct events, each with its own evidence and someone authorized to confirm it.

Bring those two changes together and a much more useful answer becomes possible. “The equipment is running. Customer acceptance is still pending. Engineering can leave the site. Support needs to follow up for a signature.”

That is the outcome we want. Below, we distinguish illustrative workplace scenarios from behavior we have tested in Rekonos and capabilities still in development.

### Four weeks with the same work order

Imagine you run operations at this service company. You have a pile of closed tickets from last month and want to know what your AI workers have learned. You could ask one to recite the service manual. A better test is to follow a repair across several desks. The next four weeks are a design exercise. Later in the article we describe controlled tests of individual capabilities.

In week one, a field technician sends a photo of the machine running again. Support hears “taken care of” at the midday meeting and takes the job off the list. Finance discovers the missing acceptance form at month-end. Everyone at the meeting told the truth. The subject of the sentence disappeared between desks. The technician meant “my work on site is done.” Support heard “we have fulfilled our obligations to the customer.”

In week two, a supervisor adds an acceptance column to the meeting template. The AI dutifully fills it with “normal.” The source says the test run was normal. Adding a field made the problem easier to see without telling anyone what would count as evidence of acceptance. The supervisor still has to hunt through the attachments on every report.

In week three, the team separates the evidence. Engineering supplies the test record. Support supplies a receipt or states what it still needs to confirm. Finance checks the settlement terms in the contract. The meeting assistant can now attach each statement to the relevant event. A successful test supports updating the test result. Customer acceptance remains open. Support has a concrete reason to call someone.

In week four, another customer turns out to have a contract allowing acceptance through a service portal. There is no paper signature. A rule that demands paper on every job would now delay a valid closure. A more useful procedure checks which form of acceptance the contract recognizes, then looks for that evidence. The team still needs to know which agreements require paper.

What survives these four weeks is a method of inquiry. Different customers can produce different answers to the same three questions. What does the contract require? Where is the evidence? What remains outstanding as of today?

### Three ways to read this guide

If you assign work, look for the sentence you can stop repeating next time. If every assignment still needs a complete explanation, the benefit to you is small.

If you manage people, ask who can turn a personal convention into a shared instruction. An experienced colleague’s notes may contain obsolete practices, special arrangements for one customer and regional customs. Sharing them indiscriminately can create more work than losing a page of notes.

If you own the technology or its review, ask what triggers a change, how it compares with the previous method and how far a rollback reaches. A controlled test can pass and the same method can still fail on real records. We describe conditions alongside examples so you can judge where the evidence ends.

### Why a good manual can still leave a gap

Suppose the knowledge base contains every contract and an excellent repair manual. When a new hire asks whether a particular customer accepts electronic sign-off, search finds clause eight. On Friday afternoon, a person processing forty tickets may never think to ask the question forty times. Having the answer and using it at the right moment are different achievements.

The manual sets out principles. A knowledge base helps locate the source. A workflow determines when to look. The ontology tells different systems what the terms mean. Learning can help identify which connection has failed.

If the contract is missing, obtain it. If the contract is available and everyone forgets to consult it, change the checklist. If people check the contract but choose the wrong customer, inspect the relationship between the device, the agreement and the customer. The remedy belongs where the mistake occurred.

Sometimes the best intervention is a correction in the source system. Ten more reminders to check a serial number cannot reconstruct a digit the warehouse never recorded. A trustworthy assistant should say where it stopped, what it needs and where it can resume.

[↑ Contents](#chapters)

<a id="ch2"></a>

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

![A mistaken deadline leads to a proposed check, paired tests, an adoption decision and observation on new work.](assets/heuristic-learning/en/learning.png)

*Figure 2. Try a counterexample too. Does the new check still preserve a firm deadline?*

### What actually changed between yesterday and today?

A worker that failed yesterday may succeed today because the model changed, someone supplied better evidence or the answer happened to come out differently. To explain an improvement, find out what carried over into the next assignment.

Consider the instruction “Keep proposals separate from decisions.” It can live in four places. Each offers a different level of assurance.

First, a memory can bring the correction back to the worker’s attention in a similar conversation. This suits personal preferences. It depends on retrieving the right memory at the right moment, and the worker still has to interpret an ambiguous statement.

Second, shared instructions can require distinct sections for decisions, open questions and items awaiting confirmation. Colleagues using the same worker can follow that convention. A new instruction may conflict with an older one. A manager wants only conclusions. An engineer wants a full account of disagreement. The audience needs to be explicit.

Third, the work procedure can change. Locate the proposal in the transcript, look for confirmation, objection or withdrawal, then compile the decision list. When a proposal appears incorrectly, reviewers can now distinguish a missed withdrawal from a withdrawal that the worker saw and ignored.

Fourth, an executable check can require a source location for each formal decision. Software can check whether the reference exists, whether the timestamp falls within the recording and whether an identifier occurs twice. Those conditions alone cannot establish whether the cited remarks support the conclusion. Separating mechanical checks from interpretation makes responsibility clearer.

Storing a preference is memory management. Editing a template by hand is configuration. Both are useful. Our particular interest in HL is whether a system can use evidence of past execution to propose a reusable change, test its effects and keep, narrow or withdraw it. A fixed threshold can play a role in that process. Crossing the threshold alone says little about the discovery of a new strategy.

### From a mistake to a method worth testing

Imagine two corrections to meeting minutes. In each, the assistant assigned a task to a person mentioned in the discussion. Compare “Chen, please take this forward” with “Please ask Chen for background.” One makes Chen responsible. The other identifies a source of information.

A proposed method might ask, for each action, who assigned what to whom. That question can stay in the review process. The reader need never see it. If there is no explicit assignment, keep the contact and leave the owner open.

Now test the method against three different statements. “I’ll take it” is a firm commitment, but the speaker must be identified. “Let engineering work out who handles it” assigns a department and leaves the individual open. “We can drop this now” cancels an earlier request. These examples test identity, the level of responsibility and the sequence of decisions. Calling them all name extraction errors would send the team looking for the wrong fix.

Ideally the result is simpler than the accumulated list of exceptions. A task can have an owner, a person to consult and someone authorized to cancel it. Minutes, project reports and ticket assignments can use the same distinctions. The next time responsibilities change, the team knows which definition to review.

### When to leave the procedure alone

Someone changes one word in the title of an internal review. The worker can make the edit without turning it into permanent guidance. At the other extreme, a list of private phone numbers nearly goes to an external recipient. One incident warrants immediate attention to permissions and the pending action.

Responding to an incident and adopting a general rule have different evidence requirements. A serious event can justify stopping work immediately. A rule that will affect many people also needs evidence about scope and side effects. Those two investigations can proceed together.

[↑ Contents](#chapters)

<a id="ch3"></a>

## Which feedback should carry forward?

When we reviewed platform usage, we found that people rarely went out of their way to click Accept or Return. Much of the useful evidence was in what they said next.

Consider three replies an office manager might send after receiving meeting notes. All three ask the assistant to do more work. They mean quite different things.

- “Could you also list who owns each action?” This could be an additional request. If it comes up after every meeting, including owners by default might be useful.
- “You’ve got the wrong owner. Chen agreed to do that.” This corrects a fact. Check the speaker and the name. Making Chen the default owner of future tasks would turn a correction into a new error.
- “This copy goes to a partner. Please remove the internal discussion.” The audience matters. The project team may still need that discussion in its own copy.

In Rekonos, someone authorized to train an AI worker can turn an explicit standing request into part of the worker’s instructions. The training history records what changed and which feedback prompted it. A one-off edit can stay with the document. A personal preference and an instruction shared by everyone using a worker have different scopes.

We’re developing ways to identify patterns across follow-up questions, document edits and subsequent actions. Behavioral evidence needs careful interpretation. Silence might mean the user was satisfied. It might also mean they downloaded the file and spent twenty minutes fixing it. If the platform cannot observe those edits, the evaluation has to leave that question open.

### An edit tells you what changed. Why did it change?

An industrial park’s weekly report lists a company under new prospects. The manager moves it to ongoing conversations. From the edit alone, a worker might learn to put this company in the second category forever.

Perhaps the company was already on last year’s list and the assistant missed it. Perhaps the team first contacted it last month and counts new prospects by first contact, even when someone enters them later. Or the older record used an English abbreviation and a name match failed. All three explanations fit the same edit.

The first calls for a history check. The second requires agreement on which date defines a new prospect. The third involves company identity and the danger of merging similar names. Until we have evidence to distinguish them, the safe observation is simply that the manager moved this entry on this occasion.

Sometimes a single useful question resolves a recurring problem. “Do we count a company as new on first contact or when it enters the system?” That answer could improve dozens of reports. A satisfaction rating would tell us little about the right date.

### When the next request keeps repeating

An analyst reads a company profile and then asks which jobs the company is advertising. If this happens repeatedly, combining the lookups makes sense in some contexts. It may also cost money and require another data source. Sometimes the analyst is preparing for an interview. Sometimes she just needs the legal name for an invoice. Hiring trends do little for an invoice.

Our design starts with an inexpensive, reversible suggestion. Offer recent hiring information when preparing interview material. If the analyst repeatedly uses it, consider including it by default on comparable interviews. Leave billing queries alone. A short suggestion and an external lookup involve different costs and permissions.

Suggestions also shape the behavior we observe. Place a hiring lookup at the top of every response and a few convenient clicks could make it look essential. Stronger evidence might include whether someone later uses the results, asks for them unprompted or requests their return after an omission. Only activity the platform has permission to observe can inform those judgments.

### What if two colleagues teach opposite lessons?

Two managers want a short weekly report. One deletes the risk details because it goes to the chief executive. The other restores them because engineers need the evidence to investigate a fault. Following the most recent edit would keep reversing the same worker’s instructions.

The useful distinction may be the audience. A management summary covers impact, ownership and decisions needed. An engineering appendix retains logs, reproduction steps and current status. Both use the same facts. When someone requests “the weekly report” without a recipient, a single question can save preparing two unnecessary versions.

A dispute about facts needs different handling. If colleagues disagree about whether a customer accepted a repair, preserve the evidence, dates and open question. Consult the authorized business source. Giving each team a different report that quietly supports its own view would leave the underlying conflict unresolved.

### The scope of forgetting

“Don’t do that anymore” might withdraw a writing preference or simply signal that this document now has a different audience. When the intent is clear, a specific response helps. “I’ll stop converting amounts to thousands by default in your weekly reports.” The user can tell immediately if the assistant misunderstood.

Retiring a practice and deleting historical evidence also have different consequences. A project nickname may disappear from common use while an audit still needs to establish which reports used it. Preferences, shared instructions and original records have their own permissions and retention requirements. Withdrawing a preference should leave the evidence behind earlier decisions intact.

[↑ Contents](#chapters)

<a id="ch4"></a>

## How a worker learns to check before saying “done”

Few things undermine confidence faster than opening a file that an assistant says it just updated and seeing the old contents.

We distinguish three outcomes. The platform can verify the expected change. It can check but finds no evidence of the change. Or it has no way to check, perhaps because the file sits in a system it cannot access.

In a test of the current behavior, the same person assigned work to the same AI worker. Twice within 30 days, the worker reported success and the expected change was missing on inspection. Rekonos then added a reminder to subsequent assignments to check the result before reporting back. Cases that the platform could not verify did not count toward the two.

The reminder applied only to that person’s work with that AI worker. It appeared in the worker’s record of recent improvements only after a later check confirmed a successful result. That tells us the reminder was in place when a verification succeeded. To establish whether it reduces errors over time, we still need to measure subsequent deliveries.

![Only a checked result with the expected change missing counts toward a reminder. An inaccessible file stays unverified.](assets/heuristic-learning/en/verification.png)

*Figure 3. In the controlled test, two misses within 30 days triggered a reminder for that user and worker.*

Think back to the repair ticket. Drafting the closing notice, sending it and receiving a signed acceptance form are three separate events. A system that can verify only the first should leave the other two open.

### What qualifies as a check?

If a colleague says the material went out, you might ask who received it, which version they got and whether it arrived. An AI worker should limit its claim to what the evidence supports.

For a file, the cheapest check is whether it exists. An older file of the same name can pass that check. A useful check locates the actual change, the folder and the content that matters. Suppose a conference moved from June to July. The cover has changed, while the registration deadline still says June. A person may need to decide whether that deadline should move too. Flag both dates with their sources before making assumptions about the second one.

For an entry in a business system, a successful submission may mean the application was received. Approval, duplicate checks and additional documents might still be outstanding. A worker with a reference number can say “Submitted, awaiting approval” and supply the number. It should check that the record exists before attaching contacts. Mistaking a wait for approval for a stalled worker could produce a duplicate application.

For a handoff, the next worker needs to open the file and distinguish verified rows from those lacking sources. A beautifully formatted spreadsheet may use merged cells, while an import tool needs a project identifier on every row. Preserving a structured detail file alongside the readable report can spare the next person a manual reconstruction.

### How a timeout can teach the wrong lesson

A worker submits an application. The page spins and eventually times out. We know the response did not arrive on time. The request could have failed before reaching the server. The server could also have completed it and lost the receipt. The screen looks much the same in both cases.

Retrying a public lookup after a reasonable interval may be appropriate. Repeating an instruction to create a customer, issue a document or send a notification could create two records or two messages. Check the transaction history, reference number or recipient first. Where there is no reliable way to check, report the uncertainty and preserve the current work.

There is a less obvious lesson for learning. Suppose two of the first five tasks on a new version stop because a computer disconnects. Attributing both to a new work method could make a good change look bad. Erasing them from every report would hide what the user experienced.

Ask two questions separately. Did the user receive the work on time? Can this observation tell us whether a particular change helped? Keep the interruption in the service record. Exclude unrelated interference from a comparison of methods. If the experiment itself is a move to a new execution environment, repeated startup failures are directly relevant. The classification follows the question.

### Choosing the right amount of verification

A disposable draft and a notice going to hundreds of people deserve different treatment. We start with three considerations. Can the action be reversed? How many downstream decisions depend on it? Is there an inexpensive, reliable check?

An internal note can go straight to its author for editing. A departmental report used to calculate bonuses needs traceable values and a formula check. External actions that are difficult to undo remain subject to the organization’s permissions and approvals. Experience should help the worker tell when to proceed and when to pause.

If every check requires someone to reread the entire source, little time has been saved. A useful delivery often highlights a handful of differences, unresolved issues and source locations. People can start where their judgment matters and retain a way to inspect the full record.

[↑ Contents](#chapters)

<a id="ch5"></a>

## When a team of AI workers can skip a step

An editorial team uses three AI workers to gather material, prepare an illustration and write a story. That sequence makes sense for a new article. Today, the editor simply asks for a shorter headline. Producing another illustration makes the editor wait for work the reader may never see.

How would you decide which step to drop? In a Rekonos team workflow test, we made illustration the candidate. Before each assignment the system recorded a judgment that the image might be unnecessary. It still ran the step. Afterward it checked whether the final piece had actually used the result.

After three consecutive runs where the image was judged unnecessary and went unused, the system could skip it on the fourth request if it again judged that no image was needed. Using the image even once during the observation period reset the count. A second editor assigning the same job kept the original workflow.

Two limits matter. Human approvals, review steps and final delivery stay in place. If a job fails or comes back for revision after a step is skipped, the workflow restores the step. The failure alone cannot establish causation. Restoring the step limits exposure while the team investigates.

This test supplied controlled judgments about what was needed and used. It checked when the workflow changes and when it recovers. How reliably an AI can tell whether an illustration helped a real editor is a separate evaluation.

![Three consecutive predictions of no need are confirmed by unused images. A fourth such prediction allows a skip. Failure or revision restores the step.](assets/heuristic-learning/en/workflow.png)

*Figure 4. The test used simulated judgments. Using an image on any run resets the count.*

### The danger of judging a contribution by what is visible

An external industry brief may pass through topic selection, research, fact-checking, drafting and review. The reader sees two pages. The fact-checker might have delivered one sentence indicating that nothing needed revision. Little of its work is visible in the final document.

Some roles contribute text. Others contribute a judgment or enforce a constraint. A translated appendix nobody reads may be a candidate for on-demand production. A compliance review with no findings tells us only that this review found no problems. Ranking every role by the number of words quoted would put important controls at the bottom.

That explains the exclusions in the illustration test. The system can learn whether to perform an optional step under particular conditions. A history of uneventful reviews gives it no authority to retire an approval.

### Where did a failed handoff go wrong?

Consider a bid. A project assistant extracts deadlines and qualifications. A records specialist locates certificates. A writer prepares the response. A manager reviews and submits. A returned bid says it lacked a valid certificate. Which worker needs to change?

Perhaps the assistant missed the stipulation that the certificate must still be valid on opening day. Perhaps the records specialist found the latest certificate and overlooked its expiry next week. Or both did their jobs and the writer copied the attachment from an old folder. Those failures concern reading the notice, comparing dates and handing over the verified version.

Adding “check expiry dates” to all four roles might make four people repeat the same lookup while the wrong file still goes out. A better handoff carries the relevant clause, required date, certificate version, expiry and verification result. The next person receives the conclusion and enough evidence to understand it.

Now the tender opening moves to a later date. Recheck the certificate because the previous conclusion depended on that date. The company description and verified office address can generally stand. Understanding which input supports a result lets a team repeat only the affected work.

### A check before combining parallel work

Parallel work creates other problems. Marketing moves an event to Saturday. An operations assistant still drafts reminders for Friday. Both pieces read well. The team spends the final hour tracing a stale date.

One useful convention is to record which version of the schedule each document used. Compare versions when assembling the package. Revisit dates, locations and arrangements affected by a change. If the only edit corrected a speaker’s job title, an earlier catering count may still be valid. Different versions alone need not send everyone back to the beginning.

These are ways to analyze a workflow. The underlying records and approval chain vary by team. Before dropping a step, write down each participant’s inputs, outputs and decisions that only they can make. That exercise often identifies the actual duplication.

[↑ Contents](#chapters)

<a id="ch6"></a>

## Turning repeated lookups into a reusable tool

Suppose procurement prepares a weekly report on late deliveries. Someone pulls the purchase orders, looks up warehouse receipts, reconciles quantities by order line and lists the items that are overdue and still short. The procurement lead may only need the last few rows.

Asking a model to reconstruct that process every week can make it read the entire order book and receipt history repeatedly. Once the team has agreed on order identifiers, unit conversions and cutoff times, a small program can do much of the reconciliation. The model can concentrate on explaining the exceptions, such as a supplier splitting a delivery and a warehouse logging one shipment as two receipts.

The distinction between saving an answer and saving a method is crucial here. Ten suppliers were late last week. One delivered this morning. A perfectly accurate answer from yesterday would mislead the team today.

We tested that distinction with 30 simulated customer records. Initially, 10 were at a particular stage. After the same query ran successfully three times across two tasks, Rekonos suggested saving the routine. We saved it as a personal, read-only tool and moved one more record into that stage. The same tool now returned 11. A second test user could not retrieve the first user’s tool.

Three successful runs triggered a suggestion to save the routine. They tell us little about how it handles a longer list. A query that reads only the first page can run perfectly and still return the wrong count. That is why successful execution and correct results need separate tests.

Rekonos can already retain working read-only routines. We’re developing ways to find worthwhile repetitions in longer sequences of actions and validate the resulting tools against past requests. For a job that takes just one lookup, building and maintaining a new tool may cost more than the work it saves.

### Deciding whether two requests belong to the same job

“Look up this company” and “Check these twenty suppliers” sound different. Both might use a stable business identifier to retrieve registration information and deliver the same fields. If the inputs are unambiguous, the second job may be a batch application of the first.

Conversely, finance and marketing may both say “Look up this company.” Finance wants the contracting entity, billing details and a check on the payee. Marketing wants recent product activity, coverage and interview contacts. Grouping those tasks by the opening words is a poor foundation for a shared tool.

Our design looks first at the actions the worker took and the kind of output it delivered. Which parts stayed fixed? Which varied only in company name, date or quantity? This helps identify candidates for reuse. It cannot establish by itself that two assignments can safely share a tool.

For example, two runs might both fetch orders, read details and prepare a list. One covers personal orders, the other a department. The same query logic may apply, but a previous account, its results and its access scope should stay behind. The tool must work under the current user’s permissions.

### Breaking a delivery report into verifiable parts

Order A calls for a hundred cartons by Friday, twelve units per carton. The warehouse records 72 cartons on Wednesday and 120 units on Thursday. Procurement asks how much remains outstanding. Adding 72 and 120 before dealing with the units would produce a meaningless total.

The order covers 1,200 units. Wednesday brought 864 and Thursday brought 120, for 984 in all. Assuming no cancellations, returns or additional receipts, 216 units remain, equivalent to 18 cartons. Each calculation can be checked separately.

Now remove the unit from Thursday’s entry. Assuming cartons would indicate an overdelivery. Assuming individual units happens to yield our earlier answer, but there is no evidence to support that assumption. A useful report identifies 864 verified units and flags the extra 120 for a unit check. The reader needs to know where the calculation stopped and why.

Next, suppose Thursday’s shipment was synchronized from both the warehouse and the supplier portal. Two receipts have the same product, quantity and date. They could also represent two trucks with identical loads. Check receipt numbers, lot identifiers, sources and reversals. Where those do not resolve the identity, present a possible duplicate for review.

After those variations, the stable part is easier to see. Fetch details by order line, normalize confirmed units, sum verified receipts and isolate incomplete rows. Interpreting conflicts and allowing exceptions require judgment. Knowing where a tool stops gives its users a reason to trust what it does handle.

### Automating part of a procedure

In our design, a long workflow may need a model only at one point. Suppose several hundred rows can be grouped under approved rules, leaving three uncertain units. A program can prepare the reconciliation. The model can consult the supporting documents and explain those three anomalies. After confirmation, the program can recompute the totals. The model need never reread the spreadsheet in full.

Now consider a table where every row is a contract clause and each obligation depends on surrounding text, amendments and effective dates. A rigid program for the entire interpretation could be expensive to maintain. Identifying versions, marking clause locations and checking for missing pages are better initial candidates. Leave the final interpretation to an authorized specialist.

Ask whether two trained colleagues given the same evidence would reliably produce the same answer for a step. If they often disagree, document the disagreement first. The record might lack a unit. The procedure might legitimately call for judgment. Forcing both situations into a single number leaves the problem unresolved.

### When to retire a tool

The warehouse upgrades its system. A field once meaning “received” now means “dispatched.” A query still returns numbers. An obvious error would be easier to find than this quiet change in meaning.

Existing personal routines can be disabled after consecutive execution failures. To address semantic changes, our design also calls for periodically sampling real requests and running an independent comparison against the original method. Pause a questionable routine while investigating whether the source, the business definition or the program changed. If both methods rely on the same mistaken field description, check an original receipt as well.

After retirement, preserve the reason the tool existed, the work it helped with and the inputs that caused trouble. The next maintainer can rebuild the useful parts without reconstructing the original author’s intentions from scratch.

[↑ Contents](#chapters)

<a id="ch7"></a>

## How a business ontology grows out of everyday work

The warehouse says the goods arrived. Procurement says inspection is incomplete. Finance says payment is on hold. If each system has one field labeled “Complete,” even a capable model will struggle to use that word consistently.

A business ontology gives people and software a shared definition of the things an organization manages. It describes their relationships, the evidence behind each status and who can take which actions. One purchase order can have several deliveries. Only some units in a delivery may pass inspection.

Consider an order for 100 units. The warehouse received 80. Quality control cleared 75 and held five for another inspection. Procurement asks how many are missing. The answer is 20. Production asks how many it can use. Under this example’s release policy, the answer is 75. Finance asks how much it can pay. That requires the contract terms and unit price.

![Of 100 units, 75 cleared inspection, 5 await reinspection and 20 have yet to arrive. The first two groups make up the 80 received.](assets/heuristic-learning/en/order.png)

*Figure 5. In this example the warehouse received 80 units, including five on hold. Production can use 75 today.*

Where do these distinctions come from? In Rekonos, several kinds of evidence can bring a gap to someone’s attention.

- Repeated searches with no match. The platform can surface terms that keep coming up without a match in business records. The owner can determine whether the term is a nickname, a missing document or something the company has never recorded.
- Repeated decisions. When the same kind of action is repeatedly rejected for similar reasons, the system can present the pattern for review. A business owner can adopt it or explain why those decisions were exceptions.
- Conflicting records. If a receipt points to no known purchase order, check the original identifier and the relationship between records. Another instruction to the model will do little to repair a missing row.

We ran a rule confirmation test with three simulated sales opportunities. The quotes were ¥800,000, ¥600,000 and ¥300,000. Test code proposed copying each quote into the buyer’s budget field. A simulated reviewer rejected all three for the same reason. “If we only have our own quote and the customer has given no budget, leave the budget blank.”

Rekonos grouped those decisions into one pattern for review. Before acceptance there was no corresponding formal rule on sales opportunities. After a simulated administrator accepted the suggestion, Rekonos recorded the rule and its source. A new colleague can now consult the rule and the original meeting notes to tell whether someone missed a field or left it empty on purpose.

That test covered the path from repeated decisions to an approved rule. Automatically adding aliases and field mappings verified by multiple people to the organization’s ontology is still in development. Several people might use “Chen’s account” to refer to a supplier, a contact or a colleague’s portfolio. Frequency alone cannot tell us whether they mean the same thing.

### A shared name, an alias and a corporate relationship

One registry lists “Greenfield Technology Limited.” A spreadsheet says “Greenfield Tech.” If contracts, registration records and a stable identifier all point to one company within this context, the shorter name is a useful search clue.

Another entry reads “Greenfield Technology East Limited.” A parent company and a subsidiary may share a brand, office and contact while remaining distinct contracting parties. Recording the relationship is valuable here. Treating the subsidiary’s name as an alias for the parent could attach contracts, invoices and payments to the wrong party.

Consider “Building Two.” A city has two industrial parks, each with a Building Two. An employee previously covered the eastern park and recently began handling the western one. Twenty earlier requests all referred to the eastern building. The next request could concern either. Look for a reliable location in the current project. Ask for clarification if ambiguity remains.

An alias needs a scope. A frequent historical match tells us what a term meant on observed assignments. Whether a person can use it as a search clue or as the basis for an action depends on the consequences of a mistaken identity. Offering several search results can be helpful. Issuing a contract requires a definite party.

### Identical field names can hide different quantities

“Amount” in finance may mean the full tax-inclusive contract value. In project management, it may mean planned expenditure this year. The figures may have matched for months because all recent contracts happened to fit inside a year. A multiyear project reveals the distinction.

Before linking two fields, establish what each record represents. What is the unit? Does the amount include tax? Does it cover a whole agreement, an individual payment or a running total as of a date? Can the figure be corrected? Is its prior value retained?

Consider a two-year contract worth ¥1.2 million. The first-year plan is ¥700,000. Actual payments in year one total ¥500,000. “How much is this project?” could mean the commitment, this year’s plan or cash already paid. Returning the largest number by default could mislead every subsequent decision.

The technical issue here is grain, or what one row represents. A single contract may have three invoices and five payments. Joining all three tables by contract number alone could pair each invoice with every payment and yield fifteen rows. If every row carries the contract value and someone sums the column, that contract counts fifteen times. Every individual row can look plausible.

Decide first what to count. For contract value, each agreement contributes once. For payments, identify valid transactions, account for voids and reversals, and aggregate by agreement. Compute each measure at its proper level before comparing them. A business ontology earns its place when people can explain what each row means and agree on the calculation.

### Can today’s facts explain yesterday?

On April 1 an engineer moves from Team A to Team B. At month-end, the supervisor asks how much repair work each team did in March. Reassign all historical tickets to the employee’s current department and some work vanishes from Team A and reappears in Team B.

The same supervisor might ask for open tickets grouped by current owner to assign follow-up work today. Current ownership is exactly what matters then. Both questions involve departments. They require different points in time.

Another customer signed on March 30. The receipt entered the system on April 3. A count of actual March acceptances may include that job. Explaining why the system sent a reminder on March 31 requires acknowledging that it had no receipt then. The date an event happened and the date the organization learned about it can differ.

This is why historical comparisons need information available at the time. Give the old worker the March 31 file and the new worker the receipt entered on April 3 and the new one has an obvious advantage. That experiment measures the benefit of more evidence, making it difficult to attribute the gain to a better method.

### When can one person’s experience become a company rule?

One department uses “international group” for overseas customers. Another uses it for an internal team. Several people using the same words still leaves two meanings. Our design treats shared usage as a reason to investigate. Before adoption, check which entities, workflows, sources and people would be affected.

Some changes suit a limited trial. When someone searches for “eastern service,” include a verified regional support team among the candidates. Show why it matched and allow other selections. Observe whether people find records more easily. Interpreting “shipped” as “signed for,” on the other hand, could affect revenue recognition and warranty dates. The business owner needs to consult policy and contracts.

Sharing a method also requires removing content that does not belong to it. A supplier manager’s private phone number, a special discount and a one-off waiver should stay out of a shared lookup routine. The transferable parts are the fields to check, the sequence and the person responsible for exceptions. Each run still uses records the current user is entitled to read.

![One status becomes two records. The engineer has a test log. Customer service still needs a signed form.](assets/heuristic-learning/en/ontology.png)

*Figure 6. Returning to the fictional repair ticket, the revised fields show customer service which calls still need to be made.*

Rekonos supports draft business entities, published versions and change history. Teams can review AI-drafted entities before use and restore earlier definitions when appropriate. Restoring definitions and repairing data are separate jobs. If a faulty relationship distorted three reports last month, find and recompute those reports and notify their readers.

### The ontology needs acceptance tests too

Counting new entities and aliases can be deceptive. More entities may make the correct choice harder. More aliases may turn one clear match into three candidates. We prefer a standing set of questions people in each department actually ask. After each change, can they still get answers with a clear meaning and scope?

For procurement, keep questions about units in transit, receipts this month and stock available to issue. Record the relevant documents, date range and a few manually reconciled examples. For service, keep questions about equipment restored but awaiting customer acceptance and jobs eligible for settlement. Rerun affected questions when definitions change.

Matching a question to a relevant entity is a useful first step. The numerical answer, agreement between departmental reports and the reader’s ability to verify the source each deserve their own check. Finding the right table is only part of understanding the business.

[↑ Contents](#chapters)

<a id="ch8"></a>

## How to tell whether a new rule broke an old skill

We gave one AI worker two simulated review records. Both flagged the phrase “internal floor price” in a customer quote. The system generated a check that could run before delivery. We tested it separately on three drafts, translated here from Chinese.

- “Our quote is ¥800,000. Internal floor price ¥650,000.” The check flagged the disclosure.
- “Our quote is ¥800,000.” The check passed the draft as expected.
- “Our quote is ¥800,000. Lowest acceptable price ¥650,000.” The check passed this draft too. It missed the same commercial risk in different words.

The check learned to recognize a particular phrase. Understanding whether a document reveals a negotiating position also requires the audience, the context and the company’s disclosure policy. The team has gained a useful check and a reason to keep a human in charge of external review.

We want three groups of examples when evaluating a change. Past mistakes with human corrections tell us whether old errors recur. Tasks that used to go well reveal damage to existing capabilities. Cases withheld from the improvement process tell us whether the new method transfers to unfamiliar work.

Rekonos already supports comparing alternative methods on evaluation tasks. Teams can also review changes to business definitions and roll back to an earlier version. For query tools, we’re adding another layer of validation. We want to retain the necessary results from the original lookup so both methods can be tested against the same information. Otherwise, a count of 11 today and 10 yesterday might just mean the records changed.

Replaying a request to create an order should compare the proposed entries without placing another order. Rolling back a rule changes future behavior. A message already sent or an incorrect record already written to a customer system still needs separate attention.

### A comparison someone else can audit

Here is a teaching example with invented numbers, separate from the product tests above. Suppose we have forty sets of meeting records reviewed by project managers. To test a method for distinguishing suggestions from decisions, give both worker versions the same transcripts, attendee lists available at the time, model and tool permissions. Present outputs in random order with the version hidden from reviewers.

Agree on acceptance before looking at results. Decisions need supporting remarks. The assistant must avoid inventing an owner or deadline and must retire canceled tasks. Wording may differ. Calling a proposal an approved decision fails the report. Where the original remarks are genuinely ambiguous, allow “pending confirmation” with an explanation of the missing evidence.

The forty paired results break down as follows.

- Both versions pass 28 cases. Most of the earlier successes survive.
- The old method fails seven cases that the new method passes. Review the mistakes that disappeared.
- The old method passes two cases that the new method fails. Put both in front of the reviewer. Averages can conceal them.
- Both versions fail three cases. They may require better speaker identification or source material.

The original method passes 30 of 40, or 75%. The new method passes 35, or 87.5%. The net gain is five reports, a rise of 12.5 percentage points. Reporting only the seven fixes would omit the two new errors.

![Across 40 paired cases, 28 still pass, 7 improve, 2 regress and 3 still fail. The pass rate rises from 75% to 87.5%.](assets/heuristic-learning/en/paired.png)

*Figure 7. Illustrative data. Five more sets of minutes pass overall. The two new failures still deserve review.*

Those numbers alone cannot settle a rollout. Suppose one regression changes “budget approval deferred” to “budget approved.” Its cost could outweigh the benefit of all seven fixes. A manager may limit initial use to discussion notes and keep approvals and payments on the original process until that failure is resolved.

Forty cases describe this sample. If thirty came from a single manager’s recurring meeting, they provide limited evidence about thirty distinct settings. A different chair, language or meeting format may expose different problems. With small samples, inspect the records that changed the conclusion before advertising a percentage across roles.

### Keeping practice and assessment separate

A system needs evidence of past mistakes to propose a repair. Seeing every answer before evaluation could also teach it to handle only those examples. Decide which evidence belongs in development and which will remain unseen until assessment.

One approach groups materials by project and date. Keep the recording, early draft, revision and final minutes of a meeting together. Otherwise the first draft might be used for practice and an almost identical version for evaluation. Use earlier material to find patterns, reserve separate projects for assessment and watch subsequent live work for regressions.

Once a failed case has been used to improve a method, it has become practice material. Keep it to check whether the same error recurs. To test unfamiliar situations, continue adding examples that have played no part in revision.

Answers can leak in unexpected places. A filename might say “Wrong owner, should be Engineer Li.” A weak grader might look only for the words “pending confirmation.” An assistant can then append those words to every report and leave the incorrect decision untouched. Acceptance needs to cover the right item, person and date.

### Which comparisons need human judgment?

Order numbers, quantities and amounts lend themselves to structured checks. Establish meaning first. Ten thousand yuan and ¥10,000 can match. A blank and zero are usually different. Changes in order matter for a top-ten ranking and may be immaterial for a complete list. The evaluation rules themselves contain business knowledge.

Minutes, copy and analysis allow much more variation. Two sentences may express the same idea in different words or opposite ideas in nearly identical words. Check support for the facts and important omissions separately from readability and audience fit. A second model can help identify doubtful passages. Contentious cases still require a person to inspect the source.

Some judgments have no same-day answer. A risk warning may be sound when written, then prompt action that prevents the delay. Scoring the warning solely on whether the delay occurred could penalize an effective intervention. Record the evidence available at the time, the response and the eventual outcome separately.

### Introducing a new method into live work

Some changes can run alongside the current workflow. A new procurement routine could read the same snapshot and generate a comparison list while the existing one supplies the official report. Review missing orders, differences in sorting and unit conversion discrepancies before customers are affected.

Once discrepancies are understood, try a narrow scope such as one warehouse, one unit convention and a group with a clear owner. Adding suppliers, changing payee accounts and initiating payments retain their existing approvals. Accurate retrieval conveys no authority to change a record.

Specify stopping conditions beforehand. Unauthorized actions, incorrectly merged customers and erroneous submissions warrant an immediate pause and an investigation into what already happened. If a result differs from the reference, isolate the affected category and check whether the reference itself could be wrong. With too few cases, the honest conclusion is insufficient evidence.

These are evaluation practices for a pilot. Rekonos has mechanisms for assessment tasks, personal routines and versioned business definitions. Complete replay of every real request, continuous comparison and automatic withdrawal across every role still require development and validation.

[↑ Contents](#chapters)

<a id="ch9"></a>

## What should a company measure after several months?

A team with good manuals, shared templates and automation scripts can keep using them. To judge the value of Rekonos, count how much follow-up people still have to do between spotting an error and getting the next delivery right.

A project manager might previously have had to catch a mistake in meeting notes, edit a template, notify everyone and check again the next week. With Rekonos, the correction can stay in the AI worker’s training history, a stable query can become a tool, and a decision that affects multiple roles can go to the business owner. Each change leaves something the team can examine separately.

We use three questions to guide that evaluation.

- Does the worker understand the job better? Compare rework caused by factual errors, omissions and misuse of rules on comparable tasks. Record changes in requirements separately. A necessary clarification, such as which of two suppliers with similar names to use, still has value.
- Does the work cost less? Compare how much content the model processes, measured in tokens, for the same workload. Then check the actual bill. Tool fees, cache pricing, review time, rework and maintenance all affect the result.
- Can the worker handle harder decisions? Retest corrected examples and assess performance on new cases. Where outcomes are available, compare earlier judgments with what happened later. For example, did projects flagged as likely to slip actually miss their deadlines? How many late projects did the assistant miss? If an alert prompted someone to intervene, record that too.

Consider a hypothetical cost comparison. Two teams each deliver 100 accepted reports. The old workflow costs ¥600 in model and tool charges and ¥400 in review and rework, or ¥10 per accepted report. With the new workflow, usage charges fall to ¥300, review and rework rise to ¥600, and maintenance adds ¥200. Each accepted report now costs ¥11. Looking at usage charges alone would reverse the conclusion.

![For 100 accepted reports, usage charges fall from ¥600 to ¥300. Review, rework and maintenance bring unit cost from ¥10 to ¥11.](assets/heuristic-learning/en/cost.png)

*Figure 8. Hypothetical costs. A ¥300 saving on usage is outweighed by ¥400 in extra review, rework and upkeep. Each accepted report costs ¥1 more.*

### Count assignments and attempts separately

A manager requests a supplier analysis on Monday, due Wednesday. The AI delivers a draft on Tuesday morning. Procurement adds three suppliers. A second attempt that afternoon double-counts one of them. A correction passes review on Wednesday. The manager received one accepted analysis. The system recorded three attempts.

Dividing by three makes the average attempt inexpensive. The manager still paid for one report. Calling both intervening changes rework would count procurement’s decision to expand the scope as a quality problem. Retain the goal, the reason for each change, the usage on each attempt and the final delivery status.

The cost of the first two attempts belongs in the cost of accepted work. Unfinished assignments also consumed resources. Include them in the relevant period’s total and report their number separately. Otherwise a team can improve its apparent cost by delivering only easy tasks and shelving the rest.

Some work crosses a month-end. A tool costs money to build this month and earns most of its savings next month. Track actual spending this month and cumulative savings since introducing the method. They can move in opposite directions. That prevents both mistaking setup cost for recurring cost and forever explaining current expenditure with promises of future savings.

### How often must a tool run to pay for itself?

Suppose designing a procurement exceptions tool costs ¥900. The old method costs ¥18 per batch including model, tool and review charges. The new routine costs ¥6 to run, with another ¥3 per batch allowed for maintenance and exceptions. For equivalent work and quality, the saving is ¥9 per run. It takes 100 runs to recover ¥900.

At five runs a day that is roughly twenty working days. At one run a week it is a hundred weeks. If the warehouse system is due to retire next quarter, the second case looks unattractive. A rare but expensive error could still justify another check. Explain that benefit as risk reduction and evaluate it separately from usage charges.

These figures illustrate the calculation. Actual input, output and cached reads may carry different prices. With a subscription, fewer tokens may leave this month’s invoice unchanged. The team might gain capacity within its existing budget or reduce overage charges. Report cash, capacity and staff time separately.

### When the mix of work changes

Month one has ninety simple lookups at ¥1 and ten investigations at ¥20. The total is ¥290, averaging ¥2.90. In month two both types become 20% cheaper, at ¥0.80 and ¥16. But the team handles fifty of each. The total rises to ¥840, averaging ¥8.40.

The monthly average suggests AI is getting more expensive. Reprice the original mix at the new rates. Ninety times ¥0.80 plus ten times ¥16 yields ¥232, or ¥2.32 each. The same basket of work did become 20% cheaper. Keep both reports. Finance needs actual spending. The person improving the process needs a like-for-like comparison.

Quality can follow a similar pattern. Once a worker becomes reliable on simple questions, colleagues give it harder ones. Overall acceptance may decline. Separate established tasks, new tasks, missing materials, permission failures and incorrect judgments before deciding whether to invest in tools, evidence or harder reasoning.

### Eventually the outcome matters

Suppose an AI worker flags projects most likely to slip each week. Preserve the evidence available when it made each assessment. Later, compare all the judgments with actual outcomes, including the ones nobody would pick for a successful demonstration.

Imagine 100 projects and ten delays. Predict on-time delivery for all 100 and the worker gets ninety answers right without identifying a single risk. A second method flags twelve, six of which later slip. Half the alerts correspond to actual delays. It identified six of ten delayed projects in advance and missed four.

A manager can now discuss trade-offs. At half an hour per alert, twelve alerts take six hours to investigate. How much would a missed critical delay cost? Separate routine projects from those that can interrupt an entire production line. A single accuracy score leaves these questions open.

Once people act on an alert, the outcome itself can change. Among the six flagged projects that finished on time, some might have finished anyway. Others might have needed additional staff because a supervisor intervened. The outcome alone cannot identify which intervention saved a deadline. Estimating business impact requires comparable groups, adequate time and an appropriate evaluation design.

Connecting past judgments to later results is a direction we want to validate. It requires an organization willing to connect the relevant records, reliable links to the original work and an account of missing data and interventions. Until then, “this risk report passed review” is easier to support than a claim about project success rates.

Our three tests on quotes, budgets and customer counts used simulated data. The editorial and verification examples used controlled workflow tests. Repairs, purchasing and meeting notes illustrate business decisions. The cost figures are hypothetical. These examples explain how the mechanisms work. Estimating savings for a particular company requires its own evidence.

[↑ Contents](#chapters)

<a id="ch10"></a>

## Starting with one assignment in your own company

Ask one person for the last deliverable that needed rework. Ask another for the original request. Put them side by side and ask, “If somebody else did this tomorrow, where would the same mistake most likely recur?” That question often yields more than a list of a hundred jobs AI might perform.

Here is a four-week pilot for a fictional property services company. The weeks describe an order of inquiry. Four weeks may yield too few examples. For infrequent work, extend the period and keep the same checks.

![Observe the workflow, split repair from acceptance, test exceptions and hand the list to a new supervisor.](assets/heuristic-learning/en/pilot.png)

*Figure 9. A fictional pilot. The handover reveals which decisions the list supports and which still need the original operator’s help.*

### Week one, observe the existing workflow

The team chooses a daily list of repairs needing follow-up for the site supervisor. The recipient is known, the data sources recur and omissions are visible. The supervisor knows which important jobs are missing. Support knows whom it called. The pilot leaves closing tickets and sending notices to people.

Define the report on day one. At 8 a.m. show the ticket, equipment, latest action, missing evidence, next owner and suggested contact time. Flag absent owners. The fact that someone handled similar equipment last week is insufficient evidence of a new assignment. Each entry should lead back to material available at preparation time.

Watch the supervisor use the report. They may ignore the history of closed repairs but copy every item affecting production to another sheet. That is a candidate improvement. Put equipment still interrupting production first. If the ticket has no shutdown indicator, identify a reliable source with the crew before adding it.

Record how long the old method takes. Fetching the list might take ten minutes, checking it twenty and sending it five. Later, retrieval falls to one minute and review rises to thirty. Measuring only the generation of a file would miss the change that matters most to the user.

### Week two, make one change you can explain

Several tickets say “handled,” although support is waiting for a call back. Separate field work from customer confirmation and require a source for the latter. Keep the model, delivery time and sources unchanged for now. A smaller change is easier to interpret.

Give a colleague outside the design group several authorized historical tickets. Ask them to decide whom to contact using each report. Can they find the evidence? When sources disagree, do they know whom to ask? If the report’s designer has to stand beside them explaining every entry, it has yet to pass a handover test.

One ticket says the site representative agreed to try the machine overnight. Some reviewers classify that as acceptance. Others disagree. The disagreement is valuable. It exposes an unresolved business definition. Take it with the original evidence to the authorized decision-maker and leave the status open meanwhile. A majority vote cannot amend a contract.

### Week three, introduce variation

Sample the night shift and weekend work. A contractor handles nights and uses a different receipt format. A customer’s factory is closed over the weekend and the earliest useful call is Monday. A supervisor will quickly abandon a report that keeps placing an unavailable contact first.

Deliberately seek edge cases. One ticket covers two machines, one repaired and one awaiting parts. Two tickets describe the same failure. A customer signed off and then reopened the ticket after a recurrence. Partial completion, duplicates and reopening deserve different treatment. One label saying “incomplete” loses information needed for the next decision.

Try automating only stable lookups with verifiable results. Keep people involved in ambiguous or contract-dependent cases. During a comparison, state which list actually drives assignments. Otherwise two groups might call the same customer from different reports.

### Week four, hand the report to someone new

Ask another site or shift supervisor to use it with normal permissions. Give them the tickets, handover instructions, approved definitions and deliverable they are entitled to see. Keep the previous supervisor’s private conversations out of the exercise. Observe where they stop.

The report might show “awaiting follow-up” with no owner. That is a gap in responsibility. The owner might appear while the attachments refuse to open. That is an access problem. The new supervisor might complete every check and simply prefer sorting by technician. A personal view could handle that without changing the company’s definition of a ticket.

End the month with a short decision record. Identify the work reviewed, independent cases observed, gaps in coverage, changes worth retaining, changes to reverse and evidence to revisit. If customer acceptance occurred only twice in four weeks, continuing to collect cases is a reasonable decision.

A useful pilot answers a plain question. Can a supervisor assign people from the list at eight in the morning and see which decisions still need personal verification?

[↑ Contents](#chapters)

<a id="ch11"></a>

## What stays when the people, model and rules change?

An early success can depend on an unusually capable operator. Staff turnover, model changes and new policies test different parts of what a company has learned.

### A new colleague inherits a method and uses their own identity

A site supervisor changes roles. Their successor needs to know where to get tickets, what deserves priority, where the acceptance evidence lives and whom to contact about a discrepancy. They rarely need every private conversation, account and attachment the previous supervisor held.

Start with a recent accepted report and work backward. Where did each field come from? Did it depend on worker instructions, an organizational definition or a file on somebody’s laptop? Can the next user retrieve the same authorized material under their own identity? A step that still relies on a departing employee’s credentials remains an incomplete handover.

Rekonos separates personal and team scopes. Sharing worker instructions leaves personal customer records and private tools under their own access controls. Extract the reusable procedure and verify the new colleague’s permissions. Seeing a task status, inspecting original evidence and acting on behalf of the company are separate privileges.

### Test a new model on familiar work

The most conspicuous change after a model switch may be the writing. A new model might sound fluid and cut an explanation in half. Look carefully at the sentence it shortened. “The customer agreed verbally. The contract still requires a signature” can become “The customer accepted the repair.” The shorter sentence changes the business meaning.

Keep representative assignments for this transition. Include common successes, expensive mistakes and cases where the right response was to stop for lack of information. Document inputs, available tools, authorized identity, acceptance criteria and decisive evidence. Rerun those tasks before handing the new model additional responsibilities.

Tools that worked in one environment may encounter different file access, script permissions or connectors elsewhere. If an old task cannot start, first identify the missing execution condition. A company can carry its definitions and evaluation criteria across models and still need to validate the new setup.

### Let a formerly good rule expire

Through June a customer signed a paper form. Starting in July, new contracts permit online acceptance while existing contracts retain their original terms. An excellent general rule has become a rule for one group of agreements.

Overwriting the old definition and interpreting all historical work under today’s terms would corrupt the record. Preserve dates, contract scope and the authority behind the change. Identify which event determines applicability. Some policies use the signing date, some use the service date and others use the effective date of an amendment. The business documents decide.

The older failures retain value. A missing signature still tests older agreements. New contracts need cases involving incomplete electronic receipts, receipts linked to different tickets and repeated submissions. A retired practice can help a team remember to verify that evidence actually belongs to this repair.

### Back to the Friday work order

Months later, another engineer writes “Replaced the bearing on line two. Test run went well.” Today’s supervisor was absent from the original argument. The report shows when the work was done and links to the test record. Customer acceptance is open. The contract permits online confirmation. Support should contact the designated signatory.

A receipt arrives in the afternoon. Its ticket number matches the equipment and the signer meets the contract requirements. The job leaves tomorrow’s follow-up list. Finance still checks settlement under its own terms. If the customer reports a new fault tomorrow, yesterday’s acceptance should leave room for that new fact.

The report looks simple. It carries an engineer’s account of the work, support’s understanding of acceptance, finance’s reading of the contract and checks left by earlier handover failures. Different people have shaped the way an AI worker handles the next assignment.

Here is our hardest test. Let the person who first taught the procedure leave the room. Give a new colleague with ordinary permissions a ticket they have never seen. Can they explain what is known, what is missing, whom to contact next and which piece of evidence would change their mind?

[↑ Contents](#chapters)

---

[Calculate cost per accepted task](../README.md) · [Read Jiayi Weng’s Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) · [What Heuristic Learning Leaves Behind](https://arxiv.org/abs/2612.48218)
