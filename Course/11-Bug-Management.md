# Testing and System Implementation — Session 11: Bug Management

> **About this source:** These are the Session 11 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed. The textbook figures (benefits of defect analysis, bug root causes, the example bug reports, the bug-tracking database design and the bug detail reports) are typed out as text, tables and ASCII diagrams. 

**Learning outcome:** LO-3: Apply the testing design plan and tools to the testing process.

**References:**
- Black, Rex. (2009). *Managing the testing process: practical tools and techniques for managing hardware and software testing*. 03. Wiley. Indianapolis. ISBN: 9780470404157.
- Burnstein, Ilene. (2003). *Practical Software Testing*. Springer. New York. ISBN: 0-387-95131-8.
- Homès, Bernard. (2012). *Fundamentals of Software Testing*. ISTE – Wiley. London – Hoboken. ISBN: 978-1-84821-324-1.

**Sub-topics:** Benefit of Defect Analysis · Bugs & Root Causes · Steps for Better Bug Reports · Bug Life Cycle · Managing Bug Tracking · Levels of Importance to Bug

---

## 1. Benefit of Defect Analysis

### 1.1 Argumentation about Defect Analysis

- Defect analysis/prevention processes help to reduce the costs of developing and maintaining software by reducing the number of defects that require our attention in both review and execution-based testing activities.
- Defect analysis/prevention processes help to improve software quality. If we identify the cause of a class of defects and change our process so that it does not reoccur, our software should be less defective with respect to that class of defects and more able to meet the customer’s requirements.
- If our software contains fewer defects, this reduces the total number of problems we must look for; the sheer volume of problems we need to address may be significantly smaller.
- Defect analysis/prevention processes provide a framework for overall process improvement activities. When we know the cause of a defect, we identify a specific area of our process that needs work. Improvements made in this area usually produce readily visible benefits.
- Defect analysis/prevention activities not only help to fine-tune an organization’s current process and practices, but also support the identification and implementation of new methods and tools so that current process continues to evolve and comes closer to being optimized.
- Defect analysis/prevention activities encourage interaction between a diverse number of staff members, the close interrelationships between specialized group activities and the quality of internal and external deliverables becomes more apparent.

### 1.2 Benefits of Defect Analysis and Prevention Processes

**Figure: Defect Analysis and Prevention** (Source: Burnstein, 2003, p. 443). A stack of nested boxes listing the benefits:

1. Reduces development and maintenance costs
2. Process is more predictable
3. Improves software quality
4. Allows focus on serious defects
5. Supports process improvement
6. Encourages diverse groups to interact

---

## 2. Bugs and Root Causes

**Figure: Bugs and their root causes** (Source: Black, 2009, p. 170)

```text
                        ┌──────────────────┐
              Might Be  │ Observed Anomaly │  Might Be
            ┌───────────┴──────────────────┴───────────┐
            ▼                                          ▼
   ┌────────────────┐                         ┌────────────────┐
   │ System Failure │                         │ False Positive │
   └───────▲────────┘                         └───────▲────────┘
           │ Could Precipitate                        │ Could Precipitate
   ┌───────┴────────┐                         ┌───────┴────────┐
   │   System Bug   │                         │    Test Bug    │
   └───────▲────────┘                         └───────▲────────┘
           │ May Cause                                │ May Cause
   ┌───────┴────────┐                         ┌───────┴────────┐
   │ Developer Error│                         │ Test Engineer  │
   │                │                         │     Error      │
   └────────────────┘                         └────────────────┘
```

Read upward: a developer error may cause a system bug, which could precipitate a system failure. A test engineer error may cause a test bug, which could precipitate a false positive. An observed anomaly might be either.

- An anomaly occurs when a tester observes an unexpected behavior. If the test environment and the tester’s actions were correct, this anomaly indicates either a system failure or a test failure.
- The failure arises from a bug in either the system or the test. The bug comes from an error committed by a software or hardware engineer (while creating the system under test) or a test engineer (while creating the test system).
- That error is the root cause.
- Usually, the aim of performing a root cause analysis isn’t to determine the exact error and how it happened. Other than flogging some hapless engineer, you can’t do much with such information.
- Instead, root cause analysis categorizes bugs into a taxonomy.

---

## 3. Levels of Importance to Bug

### 3.1 Mechanism to Assign Levels of Importance to Bugs

```text
            SEVERITY ──┐
                       ├──►  RISK PRIORITY NUMBER (RPN)
            PRIORITY ──┘
```

### 3.2 Severity

- By severity, means the impact, immediate or delayed, of a bug on the system under test, regardless of the likelihood of occurrence under end-user conditions or the effect such a bug would have on users.
- You can use the same scale used for failure mode and effect analysis (FMEA):
  1. Loss of data, hardware damage, or a safety issue
  2. Loss of functionality with no workaround
  3. Loss of functionality with a workaround
  4. Partial loss of functionality
  5. Cosmetic or trivial

### 3.3 Priority

- You use priority to capture the elements of importance not considered in severity, such as the likelihood of occurrence in actual customer use and the subsequent impact on the target customer.
- When determining priority, you can also consider whether this kind of bug is prohibited by regulation or agreement, what kinds of customers are affected, and the cost to the company if the affected customers take their business elsewhere because of the bug.
- Again, you can use a scale like the priority scale used in the FMEA:
  1. Complete loss of system value
  2. Unacceptable loss of system value
  3. Possibly acceptable reduction in system value
  4. Acceptable reduction in system value
  5. Negligible reduction in system value

### 3.4 Risk Priority Number (RPN) for the Bug

- You can multiply severity by priority to calculate a risk priority number (RPN) for the bug.
- Using this approach, the RPN can range from
  - 1 (an extremely dangerous bug) to 25 (a completely trivial bug).

$$\text{RPN} = \text{Severity} \times \text{Priority} \qquad (1 \times 1 = 1 \;\text{to}\; 5 \times 5 = 25)$$

For example, the bug detail report with dynamic information (Section 4.7) has severity 1 and priority 2, so its RPN is 1 × 2 = 2.

| Level | Severity (impact on the system) | Priority (importance to customers and the business) |
|---|---|---|
| 1 | Loss of data, hardware damage, or a safety issue | Complete loss of system value |
| 2 | Loss of functionality with no workaround | Unacceptable loss of system value |
| 3 | Loss of functionality with a workaround | Possibly acceptable reduction in system value |
| 4 | Partial loss of functionality | Acceptable reduction in system value |
| 5 | Cosmetic or trivial | Negligible reduction in system value |

---

## 4. Bug Report

All the examples in this section report the same bug, in a word processor called SpeedyWriter.

### 4.1 Example of Good Bug Report

**Example: a good bug report** (Source: Black, 2009, p. 149)

```text
Summary
Arial, Wingdings, and Symbol fonts corrupt new files.

Steps to Reproduce
1. Started SpeedyWriter editor, then created new file.
2. Typed four lines of text, repeating "The quick fox jumps over the lazy brown dog" each time.
3. Highlighted all four lines of text, then pulled down the font menu, and selected Arial.
4. All text converted to control characters, numbers, and other apparently random binary data.
5. Reproduced three out of three tries.

Isolation
New to build 1.1.018; same test case passed against builds 1.1.007 (System Test entry) through 1.1.017.
Reproduced with same steps using Wingdings and Symbol fonts.
On vague suspicion this was a formatting problem, saved file, closed SpeedyWriter and reopened file, but data corruption remained.
Saving file before changing font prevents bug.
Bug does not occur with existing files.
Only happens under Windows XP, not Solaris, Mac, or other Windows flavors.
```

### 4.2 The three sections of a good bug report

- The bug report in 4.1 contains three basic sections: summary, steps to reproduce, and isolation.
- **The summary is**
  - a one- or two-sentence description of the bug, emphasizing its impact on the customer or the system user. The summary tells managers, developers, and other readers why they should care about the problem.
    - The sentence, ‘I had trouble with screen resolutions’ is a lousy summary; the sentence, ‘Setting screen resolution to 800 by 1024 renders the screen unreadable’ is much better. A succinct, hard-hitting summary hooks the reader and puts a label on the report. Consider it your one chance to make a first impression.
- **The steps to reproduce is**
  - To provide a precise description of how to repeat the failure. For most bugs, you can write down a sequence of steps that re-create the problem. Be concise yet complete, unambiguous, and accurate.
  - This information is critical for developers, who use your report as a guide to duplicate the problem as a first step to debugging it.
- **Isolation is**
  - Refers to the results and information the tester gathered to confirm that the bug is a real problem and to identify those factors that affect the bug’s manifestation. What variations or permutations did the tester try in order to influence the behavior?

| Section | Purpose | In the good example (4.1) |
|---|---|---|
| Summary | One or two sentences on the bug's impact: why readers should care | "Arial, Wingdings, and Symbol fonts corrupt new files." |
| Steps to reproduce | A precise, concise, complete, unambiguous way to repeat the failure | 5 numbered steps, ending "Reproduced three out of three tries." |
| Isolation | What the tester did to confirm the bug is real and find influencing factors | New in build 1.1.018; also Wingdings and Symbol; saving first prevents it; not with existing files; Windows XP only |

### 4.3 Example of Incomplete Bug Report

**Example: an incomplete bug report** (Source: Black, 2009, p. 152)

```text
Summary
SpeedyWriter has trouble with Arial.

Steps to Reproduce
1. Open SpeedyWriter.
2. Type in some text.
3. Select Arial.
4. Text gets screwed up.

Isolation
N/A
```

### 4.4 Example of Confusing Bug Report

**Example: a confusing bug report** (Source: Black, 2009, p. 152)

```text
Summary
I ran SpeedyWriter for Solaris, Windows XP and Mac, and with certain fonts it seems to screw up some data.

Steps to Reproduce
1. I opened SpeedyWriter on Windows XP, then edited a couple existing files. These files contained a mix of fonts.
2. Printing of the files worked fine.
3. I created and printed a graphic, which worked okay. Some of the lines aren't real sharp, though.
4. After this, I created a new file.
5. Then, I typed in a whole bunch of random text.
6. After I typed the text, I then highlighted a few lines of it. Next, I pulled down the font menu and picked Arial out of the list.
7. The text I changed got screwed up.
8. I was able to reproduce this problem three times, which was every time I tried it.
9. I reran steps one through six on Solaris and didn't see any problems.
10. I reran steps one through six on Mac and didn't see any problems.

Isolation
I tried selecting a few of the different fonts, but only Arial has this bug.
However, it might still occur in the other fonts I didn't test.
```

| | Good (4.1) | Incomplete (4.3) | Confusing (4.4) |
|---|---|---|---|
| Summary | Specific symptom and scope: three named fonts corrupt new files | Vague: "has trouble with Arial" | Long and vague: "certain fonts", "some data" |
| Steps to reproduce | Precise and concise; reproduction rate stated | Too sketchy to repeat exactly | Padded with irrelevant steps (printing, graphics) |
| Isolation | Build, fonts, saving, existing files, platform all checked | None ("N/A") | Partial and uncertain (only some fonts tried) |

### 4.5 Design for a Basic Bug-Tracking Database

**Figure: Design for a basic bug-tracking database** (Source: Black, 2009, p. 155). A database table design view:

| Field Name | Data Type | Description |
|---|---|---|
| Bug ID (primary key) | Auto Number | The bug identifier. |
| Project Name | Text | The Project against which the bug appeared. |
| Tester | Text | The tester’s name. |
| Date Opened | Date/Time | The date the report was opened. |
| Summary | Text | The bug report summary. |
| Steps to Reproduce | Memo | How the tester was able to reproduce the bug. |
| Isolation | Memo | What the tester did to determine the bug was real, and to find influencing factors. |

Field properties of Bug ID: Field Size = Long Integer; New Values = Increment; Indexed = Yes (No Duplicates); Text Align = General.

### 4.6 A Bug Detail Report

**Example: a bug detail report** (Source: Black, 2009, p. 156). The good bug report from 4.1, printed from the database in 4.5:

| Bug ID | Project Name | Tester | Date Opened |
|---|---|---|---|
| 1 | SpeedyWriter 1.0 | Bob Chien | 7/22/2009 |

- **Summary:** Arial, Wingdings, and Symbol fonts corrupt new files.
- **Steps to Reproduce:**
  1. Started SpeedyWriter editor, then created new file.
  2. Typed four lines of text, repeating “The quick fox jumps over the lazy brown dog” each time.
  3. Highlighted all four lines of text, then pulled down the font menu, and selected Arial.
  4. All text converted to control characters, numbers, and other apparently random binary data.
  5. Reproduced three out of three tries.
- **Isolation:**
  - New to build 1.1.018; same test case passed against builds 1.1.007 (System Test entry) through 1.1.017.
  - Reproduced with same steps using Wingdings and Symbol fonts.
  - On vague suspicion this was a formatting problem, saved file, closed SpeedyWriter and reopened file, but data corruption remained.
  - Saving file before changing font prevents bug.
  - Bug does not occur with existing files.
  - Only happens under Windows XP, not Solaris, Mac, or other Windows flavors.

### 4.7 A Bug Detail Report with Dynamic Information

**Example: a bug detail report with dynamic information** (Source: Black, 2009, p. 166). It adds State, Severity, Priority, Risk Priority Number, Owner, Estimated Fix and a Status history.

| Bug ID | Project Name | Tester | State | Date Opened |
|---|---|---|---|---|
| 1 | SpeedyWriter 1.0 | Bob Chien | Assigned | 7/22/2009 |

| Severity | Priority | Risk Priority Number | Owner | Estimated Fix |
|---|---|---|---|---|
| 1 | 2 | 2 | Muhammad Zamanzadeh | 8/12/2009 |

- **Summary:** SpeedyWriter for Windows XP scribbles on the file under edit if Arial font is selected.
- **Steps to Reproduce:**
  1. Open SpeedyWriter and create a new file.
  2. Type in two or more lines of random text. (It doesn’t matter what)
  3. Highlight the text, pull down the font menu, and select Arial.
  4. Text is transformed into meaningless garbage.
  5. I was able to reproduce this problem three out of three tries.
- **Isolation:**
  - On the vague suspicion that this was just a formatting problem, I saved the file, closed SpeedyWriter and reopened the file. The garbage remained.
  - If you save the file before Arializing the contents, the bug does not occur.
  - The bug does not occur with existing files.
  - This only happens under Windows XP.
  - This bug doesn’t recur with other fonts.
- **Status:**
  - 7/23: Reviewed and opened this issue.
  - 7/29: Assigned to Muhammad, who thinks he can fix it in a couple weeks.

(RPN check: severity 1 × priority 2 = 2.)

---

## 5. Steps for Better Bug Reports

### 5.1 Environment in Dealing with Bug Reports

- Some number of bug reports will always be irreproducible or contested. Some bugs exhibit symptoms only intermittently, under obscure or extreme conditions.
- In some cases, such as system crashes and database corruption, the symptoms of the bug often destroy the information needed to track down the bug.
- Inconsistencies between test environments and the programmers’ systems sometimes lead programmers to respond, ‘works fine on my system’.
- On some projects without clear requirements, there can be reasonable differences of opinion over what is correct behavior under certain test conditions.
  - Sometimes testers misinterpret test results and report bugs when the real problem is bad test procedures, bad test data, or incorrect test cases.

### 5.2 Ten Steps for Better Bug Reports

1. **Structure:** Test thoughtfully and carefully, whether you’re using reactive techniques, following scripted manual tests, or running automated tests.
2. **Reproduce:** My usual rule of thumb is to try to reproduce the failure three times. If the problem is intermittent, report the rate of occurrence; for example, one in three tries, two in three tries, and so forth.
3. **Isolate:** See if you can identify variables — for example, configuration changes, workflow, data sets — that might change the symptoms of the bug.
4. **Generalize:** Look for places that the bug’s symptoms might occur in other parts of the system, using different data, and so forth, especially where more severe symptoms might exist.
5. **Compare:** Review the results of running similar tests, especially if you’re repeating a test run previously.
6. **Summarize:** Write a short sentence that relates the symptom observed to the customers’ or users’ experiences of quality, keeping in mind that in many bug review or triage meetings, the summary is the only part of the bug report that is read.
7. **Condense:** Trim any unnecessary information, especially extraneous test steps.
8. **Be clear:** Use clear words, avoiding especially words that have multiple distinct or contradictory meanings; for example, ‘The ship had a bow on its bow,’ and ‘Proper oversight prevents oversights,’ respectively.
9. **Neutralize:** Express yourself impartially, making statements of fact about the bug and its symptoms and avoiding hyperbole, humor, or sarcasm. Remember, you never know who’ll end up reading your bug report.
10. **Review:** Have at least one peer, ideally an experienced test engineer or the test manager, read the bug report before you submit it.

```text
  Structure → Reproduce → Isolate → Generalize → Compare → Summarize → Condense → Be clear → Neutralize → Review
```

---

## 6. Managing Bug Tracking

### 6.1 Politics and Misuse of Bug Data

- We should briefly examine political issues that are specifically related to bug data. From the most adversarial point of view, for example, you can see every bug report as an attack on a developer.
- You probably don’t — and certainly shouldn’t — intend to offend, but it helps to remember that bug data is potentially embarrassing and subject to misuse.
- Candor and honesty are critical in gathering clean bug data, but developers might distort the facts if they think you might use the data to slam them with the bug reports.
- Think of the detailed bug information your database captures as a loaded gun: an effective tool in the right hands and used with caution, but a dangerous implement of mayhem if it’s treated carelessly.

### 6.2 Don’t Fail to Build Trust

- Some situations are irretrievable. Developers who are convinced that a written bug report is one step removed from a written warning in their personnel files probably will never trust you.
- Most developers, though, approach testing with an open mind. They understand that testing can provide a useful service to them in helping them fix bugs and deliver a better product.
- How do you keep the trust and support of these developers?
  - Don’t take bugs personally, and don’t become emotional about them.
  - Submit only quality bug reports: a succinct summary, clear steps to reproduce, evidence of significant isolation work, accuracy in classification information, and a conservative estimate in terms of priority and severity. Also try to avoid cheap shot bug reports that can seem like carping.
  - Be willing to discuss bug reports with an open mind.
  - If developers want you to change something in your bug-reporting process, be open to their suggestions.

### 6.3 Don’t Be a Backseat Driver

- The test manager needs to ensure that testers identify, reproduce, and isolate bugs.
- It’s also part of the job to track the bugs to conclusion and to deliver crisp bug status summaries to senior and executive management.
- If you, as an outsider, make it your job to nag developers about when a specific bug will be fixed or to pester the development manager about how slow the bug fix process is, you are setting yourself up for a highly antagonistic situation.
- Reporting, tracking, re-testing, and summarizing bugs are your worries. Whether any particular bug gets fixed, how it gets fixed, and when it gets fixed are someone else’s concerns.

| The test team's concerns | Someone else's concerns |
|---|---|
| Identifying, reproducing and isolating bugs; reporting, tracking, re-testing and summarizing them; crisp bug status summaries for management | Whether any particular bug gets fixed, how it gets fixed, and when it gets fixed |

### 6.4 Don’t Make Individuals Look Bad

- It is a bad idea to create and distribute reports that make individuals look bad. There’s probably no faster way to guarantee that you will have trouble getting estimated fix dates out of people than to produce a report that points out every failure to meet such estimated dates.
- Creating reports that show how many bug fixes resulted in reopened rather than closed bugs, grouped and totaled by developer, is another express lane to bad relationships.
- Again, managing the developers is the development manager’s job, not yours.
- No matter how useful a particular report seems, make sure that it doesn’t bash individuals.

---

## 7. Sticky Wickets

Challenging bugs crop up on nearly every project. The most vexing are those that involve questions about correct behavior, prairie dog bugs that pop up only when they feel like it, and bugs that cause a tug-of-war over priority.

| Sticky wicket | Section |
|---|---|
| Questions about correct behavior | 7.1 Bug or Feature? |
| "Prairie dog" bugs that pop up only when they feel like it | 7.2 Irreproducible Bug |
| Tug-of-war over priority | 7.3 Deferring Trivia or Creating Test Escapes? |

### 7.1 Bug or Feature?

- Many projects have only informal specifications, and the requirements can be scattered around in emails, product road maps, and sales materials. In such cases, disagreements can arise between development and test over whether a particular bug is in fact correct system behavior.
- How should you settle these differences? Begin by discussing the situation with the developers, their manager, and your testers. Most of these disagreements arise from miscommunication. Before making a major issue out of it, confirm that all the parties are clear on what the alleged bug is and why your team is concerned.

### 7.2 Irreproducible Bug

- The challenge with irreproducible bugs comes in two flavors.
  - First, some bugs simply refuse to reproduce their symptoms consistently. This is especially the case in system testing, in which complex combinations of conditions are required to re-create problems. Sometimes these types of failures occur in clusters. If you see a bug three times in one day and then don’t see it for a week, has it disappeared, or is it just hiding? Tempting as it is to dismiss this problem, be sure to write up these bugs. Random, intermittent failures — especially ones that result in system crashes or any other data loss — can have a significant effect on customers.
  - The second category of irreproducible bugs involves problems that seem to disappear with new revisions of the system, although no specific fix was made for them. I refer to these as ‘bugs fixed by accident.’ You will find that more bugs are fixed by accident than you expect, but that fewer are fixed by accident than some project Pollyannas suggest. If the bug is an elusive one, you might want to keep the bug report active until you’re convinced it’s actually gone.

### 7.3 Deferring Trivia or Creating Test Escapes?

- While bug severity is easy to quantify, priority is not. Developing consensus on priority is often difficult. What do you do when bugs are assigned a low priority? Bugs that will not be fixed should be deferred.
- If you don’t keep the active bug list short, people will start to ignore it. However, there’s a real risk that some deferred bugs will come back to haunt you.
- What if a deferred bug pops up in the field as a critical issue? Is that a test escape? Not if my team found it and then deferred it on the advice or insistence of the project manager.
- After you institute a bug-tracking system, including the database and metrics discussed here, you will find yourself the keeper of key indicators of project status.
- Fairness and accuracy should be your watchwords in this role.
