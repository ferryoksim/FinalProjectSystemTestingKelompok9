# Testing and System Implementation — Session 3: Test Process

> **About this source:** These are the Session 3 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed, diagrams become ASCII Diagrams

**Learning outcome:** LO 1: Explain the fundamentals of testing.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics:** Test Process in Context · Test Activities and Tasks · Test Work Products · Human psychology and testing · Traceability between test basis and test work products · Tester's and developer's mindset

---

## 1. What is Test Process?

- In our previous session, we looked at the definition of testing, and identified misperceptions about testing, including that testing is not just test execution.
- However, effective and efficient testing requires test approaches that are properly planned and carried out, with tests designed and implemented to cover the proper areas of the system, executed in the right sequence and with their results reviewed regularly.
- This is a process, with tasks and activities that can be identified and need to be done, sometimes formally and other times very informally.
- There is no ‘one size fits all’ test process, but testing does need to include common sets of activities, or it may not achieve its objectives.
  - An organization may have a test strategy where the test activities are specified, including how they are implemented and when they occur within the life cycle.
  - Another organization may have a test strategy where test activities are not formally specified, but expertise about test activities is shared among team members informally.
- The ‘right’ test process for you is one that achieves your test objectives in the most efficient way. The best test process for you would not be the best for another organization (and vice versa). So, you must consider whether your actual test activities and tasks are sufficient.

## 2. Test Process in Context

The factors that influence the test process include the following (this list is not exhaustive):

- **Software development life cycle model and project methodologies being used.** An Agile project developing mobile apps will have quite a different test process to an organization producing medical devices such as pacemakers.
- **Test levels and test types being considered**; for example, a large complex project may have several types of integration testing, with a test process reflecting that complexity.
- **Product and project risks** (the lower the risks, the less formal the process needs to be, and vice versa).
- **Business domain** (e.g. mobile apps versus medical devices).
- **Operational constraints**, including:
  - budgets and resources
  - timescales
  - complexity
  - contractual and regulatory requirements.
- **Organizational policies and practices.**
- **Required internal and external standards.**

---

## 3. Test Activities & Tasks

### 3.0 Test Process Activities

A test process consists of the following main groups of activities:

1. Test planning
2. Test monitoring and control
3. Test analysis
4. Test design
5. Test implementation
6. Test execution
7. Test completion.

```text
  Test planning ──► Test analysis ──► Test design ──► Test implementation ──► Test execution ──► Test completion
        ▲                                                                                              │
        └──────────────── Test monitoring and control (runs alongside all activities) ─────────────────┘
```

### 3.1 Test Planning

- **Test Plan is**
  - Documentation describing the test objectives to be achieved and the means and the schedule for achieving them, organized to coordinate testing activities.
- Test planning involves defining the objectives of testing and the approach for meeting those objectives within project constraints and contexts.
- This includes deciding on suitable test techniques to use, deciding what tasks need to be done, formulating a test schedule and other things.

### 3.2 Test Monitoring & Control

- **Test Monitoring**
  - A test management activity that involves checking the status of testing activities, identifying any variances from the planned or expected status and reporting status to stakeholders.
- **Test Control**
  - A test management task that deals with developing and applying a set of corrective actions to get a test project on track when monitoring shows a deviation from what was planned.

- Test monitoring is the ongoing comparison of actual progress against the test plan, using any test monitoring metrics that we have defined in the test plan.
- Test progress against the plan is reported to stakeholders in test progress reports or stakeholder meetings. One option that is often overlooked is that if things are going very wrong.
- In our driving analogy, once you find out that you are headed in completely the wrong direction, the best option is to stop and re-evaluate, not continue driving to the wrong place.
- One way we can monitor test progress is by using exit criteria, also known as ‘definition of done’ in Agile development.

```text
  MONITORING                                   CONTROL
  compare actual progress     deviation?       develop and apply corrective
  against the test plan  ───────────────────►  actions to get the test project
  (metrics, exit criteria)                     back on track
          ▲                                              │
          └──────────────────────────────────────────────┘
```

### 3.3 Test Analysis

- **Test Analysis is**
  - The activity that identifies test conditions by analyzing the test basis.
- In test analysis, we analyze the test basis to identify testable features and define associated test conditions. Test analysis determines ‘what to test’, including measurable coverage criteria.
- We can say colloquially that the test basis is everything upon which we base our tests. The test basis can include
  - requirements, user stories, design specifications,
  - risk analysis reports, the system design and architecture,
  - interface specifications and user expectations.

### 3.4 Test Design

- **Test Design is**
  - The activity of deriving and specifying test cases from test conditions.
- In test design, test conditions are elaborated (at a high level) in test cases, sets of test cases and other testware.
- **Test Case is**
  - A set of preconditions, inputs, actions (where applicable), expected results and postconditions, developed based on test conditions.

Test analysis addresses ‘what to test’; test design addresses ‘how to test’.

```text
  TEST ANALYSIS                       TEST DESIGN
  ‘what to test’           ──►        ‘how to test’
```

Test design includes the following major activities:

1. Design and prioritize test cases and sets of test cases.
2. Identify the necessary test data to support the test conditions and test cases as they are identified and designed.
3. Design the test environment, including set-up, and identify any required infrastructure and tools.
4. Capture bi-directional traceability between the test basis, test conditions, test cases and test procedures.

### 3.5 Test Implementation

- **Test Implementation is**
  - The activity that prepares the testware needed for test execution based on test analysis and design.
- In test implementation, we specify test procedures (or test scripts). This involves combining the test cases in a particular order, as well as including any other information needed for test execution.
- Test implementation also involves setting up the test environment and anything else that needs to be done to prepare for test execution, such as creating testware.

Test implementation includes the following major activities:

1. Develop and prioritize the test procedures and, potentially, create automated test scripts.
2. Create test suites from the test procedures and automated test scripts (if any).
3. Arrange the test suites within a test execution schedule in a way that results in efficient test execution.
4. Build the test environment (possibly including test harnesses, service virtualization, simulators and other infrastructure items) and verify that everything needed has been set up correctly.
5. Prepare test data and ensure that it is properly loaded in the test environment.
6. Verify and update the bi-directional traceability between the test basis, test conditions, test cases, test procedures and test suites.

```text
  test cases ──(combined in a particular order)──► test procedures / test scripts
                                                        │
                                                        ▼
                                                   test suites ──► test execution schedule
```

### 3.6 Test Execution

- **Test Execution is**
  - The process of running a test on the component or system under test, producing actual result(s).
- In test execution, the test suites that have been assembled in test implementation are run, according to the test execution schedule.
- Test execution includes the following major activities:
  1. Record the identities and versions of all of the test items (parts of the test object to be tested), test objects (system or component to be tested), test tools and other testware.
  2. Execute the tests either manually or by using an automated test execution tool, according to the planned sequence.
  3. Compare actual results with expected results, observing where the actual and expected results differ.
  4. Analyze the anomalies to establish their likely causes.
  5. Report defects based on the failures observed.
  6. Log the outcome of test execution.
  7. As necessary, repeat test activities when actions are taken to resolve discrepancies.
  8. Verify and update the bi-directional traceability between the test basis, test conditions, test cases, test procedures and test results.

### 3.7 Test Completion

- **Test completion is**
  - The activity that makes test assets available for later use, leaves test environments in a satisfactory condition and communicates the results of testing to relevant stakeholders.
- Test completion activities collect data from completed test activities to consolidate experience, testware and any other relevant information.
- Test completion activities should occur at major project milestones.
- These can include when a software system is released, when a test project is completed (or cancelled), when an Agile project iteration is finished, when a test level has been completed or when a maintenance release has been completed.

Test completion includes the following activities:

1. Check whether all defect reports are closed, entering change requests or product backlog items for any defects that remain unresolved at the end of test execution.
2. Create a test summary report to be communicated to stakeholders.
3. Finalize and archive the test environment, the test data, the test infrastructure and other testware for later reuse.
4. Hand over the testware to the maintenance teams, other project teams, and/or other stakeholders who could benefit from its use.
5. Analyze lessons learned from completed test activities to determine changes needed for future iterations, releases and projects.
6. Use the information gathered to improve test process maturity, especially as an input to test planning for future projects.

---

## 4. Test Work Products

### 4.0 What is Work Products?

- ‘Work products’ is the generic name given to any form of documentation, informal communication or artefact that is used in testing (or indeed in development).
- When testing is more formal, most work products may be written documentation; when testing is very informal, the corresponding work product may just be a scrap of paper, or a note in someone’s mobile phone.
- Test work products are created as part of the test process.
- Test work products can be captured, stored and managed in:
  - Configuration management tools,
  - Or test management tools,
  - Or defect management tools.

### 4.1 Test Planning Work Product

- You will not be surprised to find that test planning work products include test plans. There may be different test plans for different test levels.
- The test plan typically includes information about the test basis, to which all the other work products will be related via traceability information.
- Test plans also include entry and exit criteria (also known as definition of ready and definition of done) for the testing within their scope – the exit criteria are used during test monitoring and control.
- A test plan is a planning document – it contains information about what is intended to happen in the future and is like a project plan. It does not contain detail of test conditions, test cases or other aspects of testing.

### 4.2 Test Monitoring & Control Products

- The work products associated with test monitoring and control typically include different types of test reports, for example:
  - Test progress reports are produced on an ongoing and/or a regular basis to keep stakeholders updated about progress, on a weekly or monthly basis, for example.
  - Test summary reports are produced at test completion milestones, as a way of summarizing the testing for a particular unit of work or test project.
- Test monitoring and control work products should address project management concerns such as budget and schedule, task completion, resource allocation, usage and effort.

### 4.3 Test Analysis Work Products

- Test analysis work products include mainly test conditions, as this is the output of the test analysis activity.
- In exploratory testing, a test charter and defect reports about defects found in the test basis as a result of test analysis can also be considered a work product from test analysis.

### 4.4 Test Design Work Products

- The main work products resulting from test design are test cases and sets of test cases that exercise the test conditions identified in test analysis.
- Sometimes the test cases at this stage are still rather vague and high-level, that is, without concrete values for inputs and expected results.
  - For example, a test case for the sales discount might be to set up four existing customers.
- High-level test cases may be difficult to reproduce the test exactly; different testers may use different test data, so the test case is not exactly repeatable.
- A junior new-hire with no domain knowledge may struggle to know what they are supposed to be doing.
  - Unless they are well supported by more experienced testers.

### 4.5 Test Implementation Work Products

- Work products for test implementation include:
  - Test procedures and the sequencing of those procedures
  - Test suites
  - Test execution schedule
- At this point, because we are preparing for test execution, we need to further refine any high-level test cases into low-level test cases that use concrete and specific data, both for test inputs and test data.
- Test implementation may also create work products that will be used by tools, for example, test scripts for test execution tools, test execution schedule, etc.

### 4.6 Test Execution Work Products

- Work products for test execution include:
  - Documentation of the status of individual test cases or test procedures
  - Defect reports
  - Documentation about which test item(s), test object(s), test tools and testware were involved in the testing
- In test execution, we want to know what happened when the tests were run. We want to know about any problems encountered that may have blocked some tests running.
  - For example, if the network was down for a time.
- We also want to know which requirements have passed all their planned tests, and any that have not yet been tested. This is particularly important when test execution is stopped rather than completed.

### 4.7 Test Completion Work Products

- The work products for test completion include the following:
  - Test summary reports
  - Action items for improvement of subsequent projects or iterations
  - Change requests or product backlog items
  - Finalized testware
- Test completion work products give closure to the whole of the test process and should provide ongoing ideas for increasing the effectiveness and efficiency of testing within the organization in the future.

### 4.8 Summary: activity → work products

| Test activity | Main work products |
|---|---|
| Test planning | Test plans (with entry and exit criteria) |
| Test monitoring and control | Test progress reports, test summary reports |
| Test analysis | Test conditions (in exploratory testing, also test charters and defect reports on the test basis) |
| Test design | Test cases and sets of test cases (often high-level) |
| Test implementation | Test procedures and their sequencing, test suites, test execution schedule, low-level test cases, test scripts |
| Test execution | Status of individual test cases/procedures, defect reports, documentation of the test items, objects, tools and testware involved |
| Test completion | Test summary reports, action items for improvement, change requests or product backlog items, finalized testware |

---

## 5. Traceability

- **Traceability is**
  - The degree to which a relationship can be established between two or more work products.
- Good traceability also supports the following:
  1. Analyzing the impact of changes, whether to requirements or to the component or system.
  2. Making testing auditable, and being able to measure coverage.
  3. Meeting IT governance criteria (where applicable).
  4. Improving the coherence of test progress reports and test summary reports to stakeholders, as described above.
  5. Relating the technical aspects of testing to stakeholders in terms that they can understand.
  6. Providing information to assess product quality, process capability and project progress against business goals.

```text
  BI-DIRECTIONAL TRACEABILITY
  test basis ◄──► test conditions ◄──► test cases ◄──► test procedures ◄──► test suites / test results
```

---

## 6. The Psychology of Testing

### 6.0 Human Psychology and Testing

Five topics:

1. Finding defects
2. Bias
3. Review and test your own work?
4. Attitudes
5. Communication

### 6.1 Finding Defects

- While dynamic and static testing are very different types of activities, they have in common their ability to find defects. Static testing finds defects directly, while dynamic testing finds evidence of a defect through a failure of the software to behave as expected.
- Identifying defects may unfortunately be perceived by developers as a criticism, not only of the product but also of its author.
- But finding defects in testing should be constructive criticism, where testers have the best interest of the developer in mind.

### 6.2 Bias

- However, there is another factor at work when we are reporting defects; the author (developer) believes that their code is correct – they obviously did not write it to be intentionally wrong.
- This confidence in their understanding is in some sense necessary for developers; they cannot proceed without it. But at the same time, this confidence creates confirmation bias.
- This reluctance to accept that their work is not perfect is why some people regard testing as a destructive activity (trying to destroy their work) rather than the constructive activity it is (trying to construct better quality software).
- Good testing contributes greatly to product quality and project quality.

### 6.3 Review & Test Your Own Work?

- Should software work product developers – business analysts, system designers, architects, database administrators and developers – review and test their own work?
- They certainly should; they have a deep understanding about the system, and quality is everyone’s responsibility.
- While that situation is gradually changing, much of the self-testing by software work product developers is either not done or is not done as effectively as it could be.

### 6.4 Attitudes

- It is a particular problem when a tester revels in being the bearer of bad news.
  - For example, one tester made a revealing – and not very flattering – remark during an interview with one of the authors. He said that he made sure that he found at least one defect in everyone’s work on a project and went through this process of ritually humiliating the programmer with each one of his colleagues. When asked why, he said, ‘I want to prove to everyone that I am their intellectual equal’. This person, while possessing many of the skills and traits one would want in a tester, had exactly the wrong personality to be a truly professional tester.
- Instead of seeing themselves as their colleagues’ adversaries or social inferiors out to prove their equality, testers should see themselves as teammates.

### 6.5 Communication

- Clearly defined objectives and goals for testing, combined with constructive styles of communication will help to avoid most negative personal or group dynamics between team members.
- We can give you some basics for good communication with your development colleagues:
  - Remember to think of your colleagues as teammates, not as opponents or adversaries.
  - Make sure that you focus on and emphasize the value and benefits of testing.
  - Recognize that your colleagues have pride in their work, just as you do, and as such you owe them a tactful communication about defects you have found.
  - Before you communicate these potentially embarrassing findings, mentally put yourself in the position of the person who created the work product.
  - Keep in mind the psychological element of cognitive dissonance.

---

## 7. Tester’s & Developer’s Mindset

- Testers and developers have different thought processes and different objectives for their work. A mindset reflects an individual’s assumptions and the way that they like to solve problems and make decisions.
- A tester’s mindset should include the following:
  1. Curiosity
  2. Professional pessimism
  3. A critical eye
  4. Attention to detail
  5. Experience
  6. Good communication skills
