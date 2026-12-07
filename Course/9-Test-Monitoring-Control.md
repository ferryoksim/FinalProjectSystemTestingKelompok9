# Testing and System Implementation — Session 9: Test Management – Monitoring & Defect Management

> **About this source:** These are the Session 9 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed. The textbook screenshots (Figures 5.1–5.3, Table 5.1, the DDP formula) became tables, a formula and ASCII diagrams, and the SmartArt became a list. 

**Learning outcomes:** LO-2: Explain the test process and types for a software project · LO-3: Apply the testing design plan and tools to the testing process.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics:** Purpose, contents and audience for test reports · Metrics used in testing · Configuration management · Definition of risk · Defect management · Product and project risks

---

## 1. Overview: Test Monitoring and Control

- **Test monitoring is**
  - A test management activity that involves checking the status of testing activities, identifying any variances from the planned or expected status and reporting status to stakeholders.
- **Test control is**
  - A test management task that deals with developing and applying a set of corrective actions to get a test project on track when monitoring shows a deviation from what was planned.
- Test monitoring is concerned with gathering data and information about test activities; test control is using that information to guide or control the remaining testing.
- Projects do not always unfold as planned. In fact, any human endeavor more complicated than a family picnic is likely to vary from plan. Risks become occurrences. Stakeholder needs evolve. The world around us changes. When plans and reality diverge, we must act to bring the project back under control, and testing is no exception.
- In some cases, the test findings themselves are behind the divergence; for example, suppose the quality of the test items proves unacceptably bad and delays test progress. In other cases, testing is affected by outside events; for example, testing can be delayed when the test items show up late or the test environment is unavailable.
- Test control is about guiding and corrective actions to try to achieve the best possible outcome for the project.

```text
  TEST MONITORING                              TEST CONTROL
  gather data and information     deviation    develop and apply corrective
  about test activities      ───────────────►  actions to guide the remaining
  (status vs plan)                             testing back on track
```

---

## 2. Metrics Used in Testing

### 2.1 The Purpose of Metrics in Testing

Test monitoring can serve various purposes during the project, including the following:

- Give the test team and the test manager feedback on how the testing work is going, allowing opportunities to guide and improve the testing and the project.
- Provide the project team with visibility about the test results and the quality of the test object.
- Measure the status of the testing, test coverage and test items against the exit criteria to determine whether the test work is done.
- Gather data for use in estimating future test efforts, including the adequacy of the test approach.

### 2.2 Common Test Metrics: the test case summary worksheet (Figure 5.1)

- We will show some examples of using metrics in testing and conclude this section with a list of other common test metrics.
- In Figure 5.1, as we could see:
  - Columns A and B show the test ID and the test case or test suite name.
  - The state of the test case is shown in column C (‘Warn’ indicates a test that resulted in a minor failure).
  - Column D shows the tested configuration, where the codes A, B and C correspond to test environments described in detail in the test plan.
  - Columns E and F show the defect (or bug) ID number (from the defect tracking database) and the risk priority number of the defect (ranging from 1, the highest risk, to 25, the least risky).
  - Column G shows the initials of the tester who ran the test.
  - Columns H to L capture data for each test related to dates, effort and duration (in hours).
- This spreadsheet can also be summarized in terms of the percentage of tests which have been run and the percentage of tests which have passed and failed.
- Figure 5.1 might show a snapshot of test progress during the test execution period, or perhaps even at test closure if it were deemed acceptable to skip some of the tests.

**Figure 5.1 — Test case summary worksheet: System Test Case Summary, Cycle One** (Source: Graham, 2019). Where one test found several bugs, they are listed together as *bug ID (RPN)*.

| A: Test ID | B: Test Suite/Case | C: Status | D: System Config | E–F: Bug ID (Bug RPN) | G: Run By | H: Plan Date | I: Act Date | J: Plan Effort | K: Actual Effort | L: Test Duration | M: Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.000 | *Functionality* | | | | | | | | | | |
| 1.001 | File | Fail | A | 701 (1) | LTW | 1/8 | 1/8 | 4 | 6 | 6 | |
| 1.002 | Edit | Fail | A | 709 (1), 710 (5), 718 (3), 722 (4) | LTW | 1/9 | 1/10 | 4 | 8 | 8 | |
| 1.003 | Font | Pass | B | | IHB | 1/10 | 1/10 | 4 | 4 | 4 | |
| 1.004 | Tables | Warn | B | 708 (15) | IHB | 1/8 | 1/9 | 4 | 5 | 5 | |
| 1.005 | Printing | Skip | | | | 1/10 | | 4 | | | Out of runway |
| | **Suite Summary** | | | | | **1/10** | **1/10** | **20** | **23** | **23** | |
| 2.000 | *Performance/Stress* | | | | | | | | | | |
| 2.001 | Solaris Server | Warn | A,B,C | 701 (1) | EM | 1/10 | 1/13 | 4 | 8 | 24 | Replan 1/11 |
| 2.002 | NT Server | Fail | A,B,C | 724 (2), 713 (2), 725 (1) | EM | 1/11 | 1/14 | 4 | 4 | 24 | Replan 1/12 |
| 2.003 | Linux Server | Skip | | | | 1/12 | | 4 | | | Out of runway |
| | **Suite Summary** | | | | | **1/12** | **1/14** | **12** | **12** | **48** | |
| 3.000 | *Error Handling/Recovery* | | | | | | | | | | |
| 3.001 | Corrupt File | Fail | A | 701 (1), 706 (2), 707 (4), 709 (1), 710 (5), 713 (2) | LTW | 1/8 | 1/9 | 4 | 8 | 8 | |
| 3.002 | Server Crash | Fail | A | 712 (6), 713 (2), 717 (1) | LTW | 1/9 | 1/10 | 4 | 6 | 6 | |
| | **Suite Summary** | | | | | **1/9** | **1/10** | **8** | **14** | **14** | |
| 4.000 | *Localization* | | | | | | | | | | |
| 4.001 | Spanish | Skip | | | | | | | | | |
| 4.002 | French | Skip | | | | | | | | | |
| 4.003 | Japanese | Skip | | | | | | | | | |
| 4.004 | Chinese | Skip | | | | | | | | | |
| | **Suite Summary** | | | | | **1/0** | **1/0** | **0** | **0** | **0** | |

Summarized as percentages: of the 14 test cases, 8 have been run (57%) and 6 skipped. Of the 8 run, 1 passed (12.5%: Font), 2 ended in Warn (25%: Tables, Solaris Server) and 5 failed (62.5%: File, Edit, NT Server, Corrupt File, Server Crash).

### 2.3 Common Test Metrics: total defects opened and closed (Figure 5.2)

- Figure 5.2 shows a graph that plots the total number of defects opened and closed over the course of the test execution so far.
- It also shows the planned test period end date and the planned number of defects that will be found.
- Ideally, as the project approaches the planned end date, the total number of defects opened will settle in at the predicted number and the total number of defects closed will converge with the total number opened.
- These two outcomes tell us that we have found enough defects to feel comfortable that we have finished, that we have no reason to think many more defects are lurking in the product and that all known defects have been resolved.

**Figure 5.2 — Total defects opened and closed chart** ("Integration and System Test Execution — System Quality Problems Analysis"; Source: Graham, 2019). In the chart:

- **Axes:** the x-axis is the date opened/closed, from 10/7 to 3/10 in two-week steps. The y-axis is the cumulative number of defects, from 0 to 2,500.
- **Curves:** a dotted line for Total Opened and a solid line for Total Closed. Both climb steadily from 10/7. By around 12/16–12/23, Total Opened has reached about 1,100 and Total Closed about 950.
- **Target:** a marker shows the predicted number of bugs integration and system test (IST) will find by the planned project end date (3/21), at about 2,000.
- **Callouts:**
  - "Exploratory testing yields more than usual number of bugs on most Fridays"
  - "Thanksgiving" (a flat spot)
  - "Confirmation testing of fixed bugs in each new release makes the total closed curve jump on Mondays and Tuesdays"
- **Key milestones:** Integration Test Entry 10/7, System Test Entry 10/21, Integration Test Exit 2/14, System Test Exit 3/21.
- N.B. Closed counts include deferred bugs.

### 2.4 Common metrics for test progress monitoring

Common metrics for test progress monitoring include:

- The percentage of planned work done in test case preparation (or percentage of planned test cases implemented).
- The percentage of planned work done in test environment preparation.
- Metrics relating to test execution, such as the number of test cases run and not run, the number of test cases passed or failed, and/or the number of test conditions passed or failed.
- Metrics relating to defects, such as defect density, defects found and fixed, failure rate and confirmation test results.
- The extent of test coverage achieved, measured against requirements, user stories, acceptance criteria, risks, code, configurations or other areas of interest.
- The status of the testing (including analysis, design and implementation) compared to various test milestones, that is, task completion, resource allocation and usage, and effort.
- The economics of testing, such as the costs and benefits of continuing test execution in terms of finding the next defect or running the next test.

- As a complementary monitoring technique, you might assess the subjective level of confidence the testers have in the test items.
- However, avoid making important decisions based on subjective assessments alone, as people’s impressions have a way of being inaccurate and colored by bias.

---

## 3. Purpose, Contents & Audiences for Test Reports

### 3.1 The Purpose of Test Reports

- Test monitoring is about gathering detailed test data; reporting test progress is about effectively communicating our findings to other project stakeholders.
- As with test progress monitoring, in practice there is wide variability observed in how people report test progress, with the variations driven by the preferences of the testers and stakeholders, the needs and goals of the project, regulatory requirements, time and money constraints and limitations of the tools available for test progress reporting.
- Often variations or summaries of the metrics used for test progress monitoring, such as Figure 5.1 and Figure 5.2, are used for test progress reporting, too.
- Regardless of the specific metrics, charts and reports used, test progress reporting is about helping project stakeholders understand the results of a test period, especially as it relates to key project goals and whether (or when) exit criteria were satisfied.
- The specific data you will want to gather will depend on your specific reports, but common considerations include the following:
  - How will you assess the adequacy of the test objectives for a given test level and whether those objectives were achieved?
  - How will you assess the adequacy of the test approaches taken and whether they support the achievement of the project’s testing goals?
  - How will you assess the effectiveness of the testing with respect to these objectives and approaches?

Table 5.1 shows an example of a chart that would allow you to report your test coverage and unresolved defects against the main product risk areas you identified in your risk analysis.

**Table 5.1 — Risk coverage by defects and tests** (Source: Graham, 2019)

| Product risk areas | Unresolved defects: Number | Unresolved defects: % | Test cases to be run: Planned | Test cases to be run: Actual | Test cases to be run: % |
|---|---|---|---|---|---|
| Performance, load, reliability | 304 | 28 | 3,843 | 1,512 | 39 |
| Robustness, operations, security | 234 | 21 | 1,032 | 432 | 42 |
| Functionality, data, dates | 224 | 20 | 4,744 | 2,043 | 43 |
| Use cases, user interfaces, localization | 160 | 15 | 498 | 318 | 64 |
| Interfaces | 93 | 8 | 193 | 153 | 79 |
| Compatibility | 71 | 6 | 1,787 | 939 | 53 |
| Other | 21 | 2 | 760 | 306 | 40 |
| **Total** | **1,107** | **100** | **12,857** | **5,703** | **44** |

(Each "%" under unresolved defects is that area's share of all 1,107 unresolved defects. Each "%" under test cases is Actual ÷ Planned for that area.)

### 3.2 The Content of Test Reports

- **Test progress report (test status report) is**
  - A test report produced at regular intervals about the progress of test activities against a baseline, risks and alternatives requiring a decision.
- **Test summary report (test report) is**
  - A test report that provides an evaluation of the corresponding test items against exit criteria.
- Both reports contain a lot of information in common; the main difference is:
  - The test progress reports are used at regular intervals throughout the project, during test activities, and would result in test control actions;
  - The test summary report is in a sense the final test progress report for the whole project, and is prepared at the end of a test activity or test level.
- When exit criteria are met, the test manager issues the test summary report. Such a report, created either at a key milestone or at the end of a test level, describes the results of a given test level. In addition to including the kind of charts and tables shown earlier (but now at the end of the time period being monitored), you might discuss important events (especially problematic ones) that occurred during testing, the objectives of testing and whether they were achieved, the test approach, strategies followed, how well they worked and the overall effectiveness of the test effort. The test summary report draws on the test progress reports over the duration of the project or test level, particularly the last one.

| | Test progress report (test status report) | Test summary report (test report) |
|---|---|---|
| When | At regular intervals throughout the project, during test activities | At the end of a test activity or test level (or a key milestone), when exit criteria are met |
| Purpose | Progress against a baseline, risks and alternatives requiring a decision; leads to test control actions | Evaluation of the test items against exit criteria; in a sense the final progress report |
| Issued by | — | The test manager |

- The contents of both test progress reports and test summary reports may include the following:
  - A summary of the testing performed.
  - Information about what occurred during the period the report covers.
  - Deviations from plan, with regard to the schedule, duration or effort of test activities.
  - The status of the testing and of product (test object) quality with respect to the exit criteria or definition of done.
  - The factors that have blocked or continue to block progress.
  - Relevant metrics, such as those relating to defects, test cases, test coverage, test activity progress, and resource consumption, as described in Section 5.3.1.
  - Residual risks (see Section 5.5).
  - Reusable test work products produced.

### 3.3 The Audience for Test Reports & The Effect on The Report

- In addition to the factors already mentioned that influence the content of a test report (either progress or summary), each test report should be tailored for the intended audience of the report.
  - For example, a test summary report which is intended for the CEO and other high-level management should be short and concise, with overview summaries of the main points.
- It may contain a summary of defects of high and other priority levels and the percentage of tests passed, but information about budget and schedule would be of more importance to them.
- A test progress report which is intended for testers and developers would include detailed information about defect types and trends, such as we saw in Figure 5.2.

| Audience | Report style |
|---|---|
| CEO and other high-level management | Short and concise, overview summaries; defect summary by priority and % of tests passed, but budget and schedule matter more |
| Testers and developers | Detailed information about defect types and trends (as in Figure 5.2) |

---

## 4. Configuration Management

- **Configuration management is**
  - A discipline applying technical and administrative direction and surveillance to identify and document the functional and physical characteristics of a configuration item, control changes to those characteristics, record and report change processing and implementation status, and verify compliance with specified requirements.
- Configuration management is a topic that often perplexes new practitioners, but, if you ever have the bad luck to work as a tester on a project where this critical activity is handled poorly, you will never forget how important it is. Briefly put, configuration management is in part about determining clearly what the items are that make up the software or system.
- Configuration management is also about making sure that these items are managed carefully, thoroughly and attentively throughout the entire project and product life cycle.
- Configuration management for testing may involve ensuring the following:
  - All test items of the test object are uniquely identified, version controlled, tracked for changes and related to each other, that is, what is being tested.
  - All items of testware are uniquely identified, version controlled, tracked for changes, related to each other and related to a version of the test item(s) so that traceability can be maintained throughout the test process.
  - All identified work products and software items are referenced unambiguously in test documentation.

---

## 5. Risk & Testing

### 5.1 Definition of Risk

- **Risk is**
  - A factor that could result in future negative consequences.
- **Risk level (risk exposure) is**
  - The qualitative or quantitative measure of a risk defined by impact and likelihood.
- Risk is a word we all use loosely, but what exactly is risk? Simply put, it is the possibility of a negative or undesirable outcome. In the future, a risk has some likelihood between 0% and 100%; it is a possibility, not a certainty.
- The likelihood of a risk becoming an outcome is one factor to consider when thinking about the risk level associated with its possible negative consequences.
- The more likely the outcome is, the worse the risk. However, likelihood is not the only consideration.

```text
  RISK LEVEL (risk exposure)  =  defined by  LIKELIHOOD (0%–100%)  and  IMPACT
```

### 5.2 Product & Project Risk

- We can classify risks into project risks (factors relating to the way the work is carried out, that is, the test project) and product risks (factors relating to what is produced by the work, that is, the thing we are testing). We will look at product risks first.
- **Product risk is**
  - A risk impacting the quality of a product.
- **Project risk is**
  - A risk that impacts project success.

#### Product Risk

- You can think of a product risk as the possibility that the system or software might fail to satisfy some reasonable customer, user or stakeholder expectation.
- Unsatisfactory software might omit some key function that the customers specified, the users required or the stakeholders were promised.
  - It might be unreliable and frequently fail to behave normally.
  - It might fail in ways that cause financial or other damage to a user or the company that user works for.
  - It might have problems with data integrity and data quality, such as data migration issues, data conversion problems, data transport problems and violations of data standards such as field and referential integrity.
  - It might have problems related to a particular quality characteristic.

#### Project Risk

- To deal with the project risks that apply to testing, we can use the same concepts we apply to identifying, prioritizing and managing product risks.
- There are direct risks such as the late delivery of the test items to the test team or availability issues with the test environment.
- There are also indirect risks such as excessive delays in repairing defects found in testing or problems with getting professional system administration support for the test environment.
- This process is very much like the risk analysis process for products.

| | Product risk | Project risk |
|---|---|---|
| Relates to | What is produced by the work (the thing we are testing) | The way the work is carried out (the test project) |
| Impacts | The quality of a product | Project success |
| Examples | Missing key function; unreliable; causes financial or other damage; data integrity/quality problems; quality characteristic problems | Direct: late delivery of test items, test environment availability. Indirect: excessive delays repairing defects, lack of system administration support |

---

## 6. Risk-based Testing & Product Quality

### 6.1 Risk Management

- Dealing with risks within an organization is known as risk management, and testing is one way of managing aspects of risk.
- For any risk, product or project, you have four typical options:
  1. **Mitigate:** Take steps in advance to reduce the likelihood (and possibly the impact) of the risk.
  2. **Contingency:** Have a plan in place to reduce the impact should the risk become an outcome.
  3. **Transfer:** Convince some other member of the team or project stakeholder to reduce the likelihood or accept the impact of the risk.
  4. **Ignore:** Do nothing about the risk, which is usually a smart option only when there’s little that can be done or when the likelihood and impact are low.
- Risk management activities include:
  - Identifying and analyzing (and re-evaluating on a regular basis) what can go wrong.
  - Determining the priority of risks, which risks are the most important to deal with.
  - Implementing actions to mitigate those risks, to reduce their likelihood or impact or both.
  - Making contingency plans to deal with risks if they do happen.

### 6.2 Risk-based Testing

- **Risk-based testing is**
  - Testing in which the management, selection, prioritization and use of testing activities and resources are based on corresponding risk types and risk levels.
- Risk-based testing is the idea that we can organize our testing efforts in a way that reduces the residual level of product risk when the system is delivered.
- Risk-based testing uses risk to prioritize and emphasize the appropriate tests during test execution, but it is about more than that.
- Risk-based testing starts early in the project, identifying risks to system quality and using that knowledge of risk to guide testing planning, specification, preparation and execution.

### 6.3 Risk Analysis

- Risk-based testing starts with product risk analysis.
- One technique for risk analysis is a close reading of the requirements specification, user stories, design specifications, user documentation and other items.
- Another technique is brainstorming with many of the project stakeholders.
- Another is a sequence of one-to-one or small group sessions with the business and technology experts in the company.
- Some people use all these techniques when they can. To us, a team-based approach that involves the key stakeholders and experts is preferable to a purely document-based approach, as team approaches draw on the knowledge, wisdom and insight of the entire team to determine what to test and how much.

---

## 7. Defect Management

### 7.1 What are Defect Reports For?

- When running a test, you might observe actual results that vary from expected results. One of the major goals of testing is to find problems.
- To be precise, we sometimes draw a distinction between an incident or anomaly on the one hand and defects or bugs on the other. An incident or anomaly is any situation where the system exhibits questionable behavior, and a defect is some problem, imperfection or deficiency in the item we are testing.
- We log these defects so that we have a record of what we observed and can follow it up and track what is done to correct it, whether or not it turns out to be a problem in the work product we are testing or something else.
- This is defect management.
- The defect detection percentage (DDP), which compares field defects with test defects, can be a useful metric of the effectiveness of the test process.
- Here is an example of a DDP formula that would apply for calculating DDP for the last level of testing prior to release to the field:

$$\text{DDP} = \frac{\text{defects (testers)}}{\text{defects (testers)} + \text{defects (field)}}$$

- In some projects, a very large number of defects are found. Even on smaller projects where 100 or fewer defects are found, you can easily lose track of them unless you have a process for reporting, classifying, assigning and managing the defects from discovery to final resolution.

### 7.2 Objectives for Defect Reports

- A defect report contains a description of the misbehavior that was observed and classification of that misbehavior.
- As with any written communication, it helps to have clear goals in mind when writing. Typical objectives for such reports include the following:
  - To provide developers, managers and others with detailed information about the behavior observed (the adverse event), that is, the defect.
    - This will enable them to identify specific effects, to isolate the problem with a minimal reproducing test, and to correct the defect(s) as needed or to otherwise resolve the problem.
  - To support test managers in the analysis of trends in aggregate defect data, either for understanding more about a particular set of problems or tests, or for understanding and reporting the overall level of system quality.
    - This will enable them to track the quality of the work product and the impact on the testing. For example, if a lot of defects are being reported, the testers will do less testing, since their time is taken with writing defect reports. This also means that more confirmation tests will be needed.
  - To enable defect reports to be analyzed over a project, and even across projects, to give information and ideas that can lead to development and test process improvements.

### 7.3 Good Defect Report

- A good defect report is a technical document. In addition to being clear for its goals and audience, any good report grows out of a careful approach to researching and writing the report.
- You should also try to isolate the defect by making carefully chosen changes to the steps used to reproduce it. In isolating the defect, you help guide the developer to the problematic part of the system. You also increase your own knowledge of how the system works, and how it fails.
- Think outside the box. Some test cases focus on boundary conditions, which may make it appear that a defect is not likely to happen frequently in practice.
- We have found that it’s a good idea to look for more generalized conditions that cause the failure to occur, rather than simply relying on the test case.

### 7.4 Components of a Defect Report

A defect report filed during dynamic testing typically includes the following:

1. An identifier.
2. A title and short summary of the defect being reported.
3. Date of the defect report, issuing organization, the date and time of the failure, the name of the tester, that is, the author of the defect report.
4. The scope or degree of impact (severity) of the defect on the interests of stakeholder(s).
5. The development life cycle activity(s) or sprint in which the defect was observed.
6. A description of the defect to enable reproduction and resolution, such as the steps to reproduce and the isolation steps tried.
7. The expected and actual results of the test.
8. Urgency/priority to fix.
9. State of the defect report (for example open, deferred, duplicate, waiting to be fixed, awaiting confirmation testing, re-opened, closed).
10. Conclusions, recommendations and approvals.
11. Global issues, such as other areas that may be affected by a change resulting from the defect.
12. Change history, such as the sequence of actions taken by project team members with respect to the defect, to isolate, repair and confirm it as fixed.
13. References, including the test case that revealed the problem, and references to specifications or other work products that provide information about correct behavior.

### 7.5 Lifecycle of a Defect Report (Figure 5.3)

**Figure 5.3 — Defect report life cycle** (Source: Graham, 2019). The states are circles and the transitions are labelled arrows.

```text
  MAIN PATH
  (Reported) ─Reviewed─► (Opened) ─Approved for repair─► (Assigned) ─Repaired─► (Fixed) ─Confirmed to be repaired─► (Closed)

  SIDE PATHS
  (Reported) ─Bad report──────────────► (Rejected) ─Rewritten─► (Reported)
  (Opened)   ─Not a problem───────────► (Rejected)
  (Opened)   ─Declined for repair─────► (Deferred) ─Gathered new information─► (Reopened)
  (Fixed)    ─Failed confirmation test► (Reopened)
  (Closed)   ─Problem returned────────► (Reopened)
  (Reopened) ─Approved for re-repair──► (Assigned)
```

| From state | Transition | To state |
|---|---|---|
| Reported | Reviewed | Opened |
| Reported | Bad report | Rejected |
| Rejected | Rewritten | Reported |
| Opened | Approved for repair | Assigned |
| Opened | Not a problem | Rejected |
| Opened | Declined for repair | Deferred |
| Assigned | Repaired | Fixed |
| Fixed | Confirmed to be repaired | Closed |
| Fixed | Failed confirmation test | Reopened |
| Deferred | Gathered new information | Reopened |
| Closed | Problem returned | Reopened |
| Reopened | Approved for re-repair | Assigned |
