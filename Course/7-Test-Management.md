# Testing and System Implementation — Session 7: Test Management – Organization & Planning

> **About this source:** These are the Session 7 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed, and the SmartArt diagrams became lists. Two places where the slides stop mid-thought are marked in italics. 

**Learning outcomes:** LO-2: Explain the test process and types for a software project · LO-3: Apply the testing design plan and tools to the testing process.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics:** Independent testing · Tasks of a test manager and tester · The purpose and content of a test plan · Entry & exit criteria · Test execution schedule · Factors influencing the test effort · Test estimation techniques · Test Plan

---

## 1. Independent Testing

### 1.1 Overview

- For this session, we’ll look at the organizational and managerial implications of independence. Testing tasks may be done by people with a specific testing role, for example with tester as part of their job title, but testers are definitely not the only people who do testing.
  - Developers, business analysts, users and customers also do testing tasks for different reasons and at different times.
- Even those who are full-time testers may do a variety of different tasks at different times. But if lots of people do testing, why have people dedicated to it?
- One reason is that the view of a different person, especially one who is trained to look for problems, can be much more effective at finding those problems. Many organizations, especially in safety-critical areas, have separate teams of independent testers to capitalize on this effect.

### 1.2 Level of Independence

- Moving toward independence, you find an integrated tester or group of testers working alongside the developers, but still within and reporting to the development manager.
  - For example, developers may test each other’s code after testing their own, or a tester on an Agile team may help developers and do some independent testing within the team. Pair programming is one way of having another pair of eyes on the code as it is being developed, whether it is two developers pairing, or a developer and a tester.
- A further level of independence would be to have a team of testers who are independent and outside the development team, reporting to project management or business management.
- In fully independent testing, you might see a separate test team reporting into the organization at a point equal to the development or project team or at a higher level.
- You might find specialists in the business domain (such as users of the system), specialists in technology (such as database experts), and specialists in testing (such as security testers or performance test experts) in a separate test team, as part of a larger independent test team, or as part of a contracted outsourced test team.

```text
  LESS INDEPENDENT ─────────────────────────────────────────────────────────────► MORE INDEPENDENT
  Developers test each      Integrated tester(s)       Independent test team       Fully independent test team
  other's code / pair  ──►  within the dev team,  ──►  outside the dev team,  ──►  reporting at a level equal to
  programming               reporting to the dev       reporting to project or     or higher than development/project;
                            manager                    business management         may include specialists or be outsourced
```

### 1.3 Potential Benefits of Independence

- An independent tester can often see more, different defects than a tester working within a development team – or a tester who is by profession a developer. An independent tester brings a different set of assumptions to testing and to reviews.
- An independent test team often has a separate budget, which helps ensure the proper level of money is spent on tester training, testing tools, test equipment and so forth. In addition, in some organizations, testers in an independent test team may find it easier to have a career path that leads up into more senior roles in testing.

### 1.4 Potential Drawbacks of Independence

- Independent test teams are not risk-free. It is possible for the testers and the test team to become isolated. This can take the form of interpersonal isolation from the developers, the designers, and the project team itself.
  - This leads to communication problems, feelings of alienation and antipathy, a lack of identification with and support for the project goals, spontaneous blame festivals and political backstabbing.
- Independence is not a replacement for familiarity. Although an independent view sees things that those closer to it miss, those who know the code or the test object best may be able to see some things that the independent tester would miss because of their limited knowledge.
- It is not a case of independence is always best, but of getting the best balance between independence and familiarity.

| Potential benefits | Potential drawbacks |
|---|---|
| Sees more, different defects; brings a different set of assumptions | Isolation from developers, designers and the project team (communication problems, alienation, blame, backstabbing) |
| Separate budget for training, tools and equipment | Independence is not a replacement for familiarity: insiders may see things the independent tester misses |
| Easier career path into senior testing roles | The aim is the best balance between independence and familiarity |

### 1.5 Independence Varies

- Due to a desire for the benefits of an independent test team, companies sometimes establish them, only to break them up again later.
  - Why does that happen? A common cause is the failure of the test manager to effectively manage the risks of independence listed above.
- Testers take to acting as enforcers of process or as auditors, without a proper management mandate and support. Resentments and pressures build, until at last the organization decides that the independent test team causes more problems than it solves.
- The type of SDLC also influences the level of independence of testing. In Agile development, a tester may provide some independence as part of the development team. Product owners may perform acceptance testing to validate user stories at the end of each iteration.

---

## 2. Tasks of a Test Manager & Tester

### 2.1 Overview

- Two roles that are found within many organizations are those of the test manager and the tester, though the same people may play both roles at various points during the project.
- The activities and tasks performed by these two roles will vary, depending on the organization, the project and product context, and the skills of the individuals.
- **Test manager is**
  - The person responsible for project management of testing activities and resources, and evaluation of a test object. The individual who directs, controls, administers, plans and regulates the evaluation of a test object.
- **Tester is**
  - A skilled professional who is involved in the testing of a component or system.

### 2.2 Test Manager Tasks

- A test manager tends to be the person tasked with overall responsibility for the test process and successful leadership of the test activities.
- The test manager role may be performed by someone who holds this as their full-time position (a professional test manager), or it might be done by a quality assurance manager, project manager or a development manager.
- The test manager tasks may also be done by a senior tester. Whoever is playing the role, expect them to plan, monitor and control the testing work.
- A test manager may be a single person trying to ensure that all testing is done as well as it can be, or a test manager may have one or more teams of people reporting to them.

Typical tasks of the test manager role may include the following:

1. At the outset of the project, in collaboration with the other stakeholders, devise the test objectives, organizational test policies, and test strategies.
2. Plan the test activities, based on the test objectives and risks, and the context of the organization and the project.
3. Coordinate the test plan(s) with other project stakeholders, project managers, product owners and anyone else who may affect or be affected by the project or the testing.
4. Lead, guide and monitor the analysis, design, implementation and execution of the tests, monitor test progress and results, and check the status of exit criteria (or definition of done).
5. Prepare and deliver test progress reports and test summary reports, based on information gathered from the testers.
6. Produce suitable metrics for measuring test progress and evaluating the quality of the testing and the product (test object).

### 2.3 Tester Tasks

- As with test managers, projects should include testers at the outset. In the planning and preparation of the testing, testers should review and contribute to test plans, as well as analyzing, reviewing and assessing requirements and design specifications.
- In Agile development, testers are involved in every iteration or sprint, performing a wide variety of testing tasks on whatever is being developed at the time, so they are continuously involved throughout. They may be reviewing user stories and identifying test conditions, implementing the tests, running them and reporting on results.
- Testers may have specializations such as test analysis, test design, specific test types (especially non-functional testing), or test automation.

Typical tasks of the tester may include the following:

1. Reviewing and contributing to test plans from the tester perspective.
2. Analyzing, reviewing and assessing requirements, user stories and acceptance criteria, specifications and models for testability and to detect defects early.
3. Designing, setting up and verifying test environment(s), coordinating with system administration and network management.
4. Creating a detailed test execution schedule (for manual tests).
5. Executing the tests, evaluating the results and documenting deviations from expected results as defect reports.
6. Using appropriate tools to help the test process.

| | Test manager | Tester |
|---|---|---|
| Focus | Overall responsibility for the test process; plan, monitor and control the testing work | Hands-on testing of a component or system |
| Planning | Devises test objectives, policies and strategies; plans and coordinates test plans | Reviews and contributes to test plans from the tester perspective |
| Execution | Leads, guides and monitors analysis, design, implementation and execution; checks exit criteria | Sets up test environments, creates the detailed execution schedule, executes tests, writes defect reports |
| Reporting | Test progress and summary reports; metrics | Documents deviations from expected results as defect reports |

---

## 3. Test Planning & Estimation

- In this section, we’ll talk about a complicated trio of test topics: plans, estimates and strategies.
- Plans, estimates and strategies depend on a number of factors, including the level, targets and objectives of the testing we are setting out to do.
- Writing a plan, preparing an estimate and selecting test strategies tend to happen concurrently and ideally during the planning period for the overall project, though we must be ready to revise them as the project proceeds and we gain more information.
- Let’s look closely at how to prepare a test plan, examining issues related to planning for a project, for a test level, for a specific test type and for test execution. We’ll discuss selecting test strategies and ways to establish adequate exit criteria for testing.

---

## 4. The Purpose & Content of a Test Plan

### 4.1 Test Plan Content

- **What is a Test Plan?**
  - A Test Plan is a document that outlines the strategy, scope, resources, schedule, and objectives for testing activities. It serves as a roadmap for the testing process.
- **Key Components of a Test Plan**
  - **Test Objectives** – Define the goals of testing (e.g., detect defects, validate functionality).
  - **Scope** – Specify what will and will not be tested.
  - **Test Items** – Identify the components or systems to be tested.
  - **Resources** – Assign roles and responsibilities to the testing team.
  - **Test Environment** – Detail hardware, software, and tools needed for testing.
  - **Schedule** – Establish timelines and milestones.
  - **Risks and Mitigation** – Highlight potential risks and strategies to address them.

### 4.2 Why the test plan is important

We have three main reasons why the test plan is important for testing:

- **Improves Communication:** Ensures all stakeholders align on goals and scope.
- **Reduces Risks:** Identifies and addresses potential issues early.
- **Ensures Coverage:** Tracks progress and ensures all critical areas are tested.

### 4.3 Test planning

- **Test planning is**
  - The activity of establishing or updating a test plan.
- The test planning process and the plan itself serve as vehicles for communicating with other members of the project team, testers, peers, managers and other stakeholders.
- This communication allows the test plan to influence the project team and allows the project team to influence the test plan.
- This is especially important in the areas of organization-wide testing policies and motivations; test scope, objectives, and critical areas to test; project and product risks, resource considerations and constraints; and the testability of the item under test.
- The test plan becomes a record of previous discussions and agreements between the testers and the rest of the project team; thus, test planning is an ongoing activity performed throughout the product’s life cycle (and beyond into maintenance).
- The test plan helps us manage change. During early stages of the project, as we gather more information, we revise our plans.
- As the project evolves and situations change, we adapt our plans. Written test plans give us a baseline against which to measure such revisions and changes. Furthermore, updating the plan at major milestones helps keep testing aligned with project needs.

### 4.4 Structured Approach to Creating Test Plans

1. **Analyze Requirements**
   - Review requirements to identify testing needs.
   - Understand critical functionalities and risks.
2. **Define Test Strategy**
   - Select methods, tools, and types of testing (e.g., manual or automated).
   - Consider risk-based testing for prioritization.
3. **Create a Timeline**
   - Develop a schedule for key testing milestones.
4. **Allocate Resources**
   - Assign team roles and responsibilities (e.g., test lead, automation engineer).
5. **Identify Risks**
   - Analyze technical and business risks, and plan mitigation strategies.

```text
  Analyze Requirements ──► Define Test Strategy ──► Create a Timeline ──► Allocate Resources ──► Identify Risks
```

---

## 5. Test Strategy & Test Approach

- **Test strategy (organizational test strategy) is**
  - Documentation that expresses the generic requirements for testing one or more projects run within an organization, providing detail on how testing is to be performed, and is aligned with the test policy.
- **Test approach is**
  - The implementation of the test strategy for a specific project.
- A test strategy is the general way in which testing will happen within each of the levels of testing, independent of project, across the organization.
- Since the test approach is specific to a project, you should define and document the approach in the test plans, refining and providing further detail in the test designs.

```text
  TEST POLICY ──► TEST STRATEGY (organization-wide, independent of project)
                        │
                        ▼  implemented for a specific project as
                  TEST APPROACH ──► documented in the TEST PLANS ──► refined in the TEST DESIGNS
```

- Deciding on the test approach involves careful consideration of the testing objectives, the project’s goals and overall risk assessment.
- These decisions provide the starting point for planning the test process, for selecting the test design techniques and test types to be applied, and for defining the entry and exit criteria.
- In your decision-making on the approach, you should take into account the project, product and organization context, issues related to risks, hazards and safety, the available resources, the team’s level of skills, the technology involved, the nature of the system under test, the organization’s test objectives and any applicable regulations.
- The choice of test approaches or strategies is one powerful factor in the success of the test effort and the accuracy of the test plans and estimates.
- This factor is under the control of the testers and test managers. Of course, having choices also means that you can make mistakes, so we’ll go into more detail about how to pick the right test strategies in a minute.
- First, though, let’s survey the major types of test strategies that are commonly found, as following:

*(The slides end here; the list of test strategy types is not included in the deck.)*

---

## 6. Entry Criteria & Exit Criteria

### 6.1 Entry Criteria

- **Entry criteria / definition of ready is**
  - The set of conditions for officially starting a defined task.
- Two important things to think about when determining the approach and planning the testing are: how do we know we are ready to start a given test activity, and how do we know we are finished?
- The factors to consider in such decisions are called entry and exit criteria or in Agile development, definition of ready and definition of done (DoD).
- Why are entry criteria important? If everything needed for testing to go ahead is in place before you start, the testing will go much more smoothly.

Typical entry criteria include the following:

1. Availability of testable requirements, user stories and/or models.
2. Availability of test items that have met the exit criteria for any previous test levels.
3. Availability of the test environment.
4. Availability of necessary test tools and any other materials needed.
5. Availability of test data and other necessary resources.
6. Availability of staff for testing tasks.
7. Availability of the component or system to be tested, in a state where tests can be done, that is, availability of the test object.

### 6.2 Exit Criteria

- **Exit criteria (completion criteria / test completion criteria / definition of done) is**
  - The set of conditions for officially completing a defined task.
- When writing exit criteria, we try to remember that a successful project or iteration is a balance of quality, budget, schedule and feature considerations.
- This is important in each sprint and is important in other development life cycles when exit criteria are applied at the end of the project.
- Why are exit criteria important? If we do not think about ‘How will we know we are done’ beforehand, then we may stop before we have done enough testing (increasing risk) or we might keep testing when we have done enough (not likely but possible, and this would be wasteful).

Typical exit criteria include the following:

1. **Tests:** the number planned, prepared, run, passed, failed, blocked, skipped etc. are acceptable.
2. **Coverage:** the extent to which the test basis (for example requirements, user stories), risk, functionality, supported configurations, and the software code have been tested.
3. **Defects:** the number known to be present, the arrival rate, the number estimated to remain, the number resolved and the number of unresolved defects are within an agreed limit.
4. **Quality:** the status of the important quality characteristics for the system, for example reliability, performance efficiency, usability, security and other relevant quality characteristics are adequate.
5. **Money:** the cost of finding the next defect in the current level of testing compared to the cost of finding it in the next level of testing.
6. **Schedule:** the project schedule implications of starting or ending testing.
7. **Risk:** the undesirable outcomes that could result from shipping too early.

| | Entry criteria | Exit criteria |
|---|---|---|
| Agile name | Definition of ready | Definition of done (DoD) |
| Answers | How do we know we are ready to start a given test activity? | How do we know we are finished? |
| Why it matters | Testing goes much more smoothly if everything needed is in place | Avoids stopping too early (risk) or testing too long (waste) |
| Typical items | Availability of requirements, test items, environment, tools, data, staff, test object | Tests, coverage, defects, quality, money, schedule, risk |

---

## 7. Test Execution Schedule

- Part of test management is the management of tests. Once test cases and test procedures have been designed and implemented, they may be assembled into test suites for convenience of running sets of tests together.
- A schedule for the execution of the test suites should be based on a number of factors, including
  - The priorities of the tests (from risk analysis),
  - Technical or logical dependencies of tests or test suites,
  - The type of tests,
    - For example confirmation tests after defects have been fixed, or regression tests.
- These factors need to be balanced with a sensible and efficient sequence of executing the tests.
- In Agile development, rapid feedback from tests is key to efficient working of the team, but this means that the test execution schedule is biased toward confirmation tests and short tests, which can be run quickly.
- This also shows why it is important to be able to identify (or tag) tests so that they can be assembled into different test suites for different execution schedules, something that is particularly important for automated tests.
- It is more likely to be the tester or the team rather than the test manager who is making the test execution schedule, but whoever does it, they need to balance the trade-off between efficiency, priority of the tests and the objective of the test execution at the time.

---

## 8. Factors Influencing the Test Effort

- **Test estimation is**
  - The calculated approximation of a result related to various aspects of testing, (for example, effort spent, completion date, costs involved, number of test cases, etc.), which is usable even if input data may be incomplete, uncertain or noisy.
- In this section, we’ll look at test estimation, first describing how to go about estimating testing, what it will involve and what it can cost, and then looking at factors that influence the test effort, many of which are significant for testing even though they are not part of what we are estimating when we estimate testing.

### 8.1 Estimating What Testing Will Involve & What It Will Cost

- The testing work to be done can often be seen as a subproject within the larger project. We can adapt fundamental techniques of estimation for testing. We could start with a work-breakdown structure that identifies the stages, activities and tasks.
- Starting at the highest level, we can break down a testing project into major activities using the test process that has been explained before: test planning, test monitoring and control, test analysis, test design, test implementation, test execution and test completion.
- Within each activity, we identify tasks and perhaps subtasks. To identify the activities and tasks, we work both forward *(the sentence is cut off on the slide)*.

```text
  TESTING PROJECT (work-breakdown structure)
  ├── Test planning                ── tasks ── subtasks
  ├── Test monitoring and control  ── tasks ── subtasks
  ├── Test analysis                ── tasks ── subtasks
  ├── Test design                  ── tasks ── subtasks
  ├── Test implementation          ── tasks ── subtasks
  ├── Test execution               ── tasks ── subtasks
  └── Test completion              ── tasks ── subtasks
```

- Typically, performance tests need to be run in a special test environment that is designed to look like the production or field environment, at least in those ways which would affect response time and resource utilization.
- Performance test environment acquisition and configuration is an activity in the test implementation activity. Performance tests need special tools to generate load and check response.
- Finally, in many cases a detailed test plan is written for performance testing, due to its differences from other test types. Performance testing planning is a task in test planning. You now estimate the time required to draft, review and finalize a performance test plan.

---

## 9. Test Estimation Techniques

- **Expert-Based Estimation**
  - Relies on the collective wisdom of the team.
  - Involves consulting people with expertise in the tasks to be done.
  - Example: Using brainstorming, whiteboards, sticky notes, or project management tools.
- **Key Approach:**
  - Predict milestones and end dates using team inputs.
  - Often referred to as Bottom-Up Estimation, as it starts from individual tasks at the lowest level of a Work Breakdown Structure (WBS).
- **Metrics-Based Estimation**
  - Leverages data from past projects or industry benchmarks.
  - Analyzes historical metrics like test case creation rates, defect detection rates, and testing durations.

| | Expert-based estimation | Metrics-based estimation |
|---|---|---|
| Relies on | The collective wisdom of the team; people with expertise in the tasks | Data from past projects or industry benchmarks |
| How | Brainstorming, whiteboards, sticky notes, project management tools; bottom-up from the lowest level of the WBS | Analyzing historical metrics (test case creation rates, defect detection rates, testing durations) |
