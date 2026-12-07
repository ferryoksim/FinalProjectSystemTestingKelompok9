# Testing and System Implementation — Session 1: Foundation of Testing

> **About this source**
> - **What it is:** The lecture slides for Session 1 (*Foundation of Testing*) of Testing and System Implementation course, adapted into a readable document. The slide text is kept word for word.
> - **What was changed:** The title, sub-topics, section-divider and closing slides were removed. Slides marked "(cont..)" were merged into their sections. The SmartArt diagrams were recovered as text. Figure 1.1 (four typical scenarios) became a table. Figure 1.2 (multiplicative increases in cost) became a table plus an ASCII bar chart. The two "Testing Principles" slides, a list of the seven names and the textbook's Table 1.1, were merged into one table.

**Learning outcome:** LO 1: Explain the fundamentals of testing.

**References:**
- Dorothy Graham, Rex Black, Erik van Veenendaal. (2019). *Foundations of Software Testing: ISTQB Certification*, 4th Edition. Cengage Learning. Hampshire, UK. ISBN: 9781473764798.
- Black, Rex. (2009). *Managing the testing process: practical tools and techniques for managing hardware and software testing*. 03. Wiley. Indianapolis. ISBN: 9780470404157.

**Sub-topics:** Definition of Testing · Test Objectives · Quality Assurance · Errors, Defects & Failures · Principles in Testing

---

## 1. What is Testing?

- Software systems, in the sense that we know them, are a recent innovation, less than 70 years old, but have already transformed daily life around the world. Thomas Watson, the one-time head of IBM, famously predicted that only about five computers would be needed in the whole world.
- This vastly inaccurate prediction was based on the idea that information technology was useful only for business and government applications, such as banking, insurance and conducting a census.
- Now, everyone who drives a car is using a machine not only designed with the help of computers, but which also contains more computing power than the computers used by NASA to get Apollo missions to and from the Moon.
- Mobile phones are now essentially handheld computers that get smarter with every new model. The Internet of Things (IoT) now gives us the ability to see who is at our door or turn on the lights when we are nowhere near our home.
- However, in the software world, the technological triumph has not been perfect. Almost every living person has been touched by information technology, and most of us have dealt with the frustration and wasted time that occurs when software fails and exhibits unexpected behaviors.
- Some unfortunate individuals and companies have experienced financial loss or damage to their personal or business reputations because of defective software. A highly unlucky few have even been injured or killed by software failures, including by self-driving cars.
- One way to help overcome such problems is software testing, when it is done well. Testing covers activities throughout the life cycle and can have a few different objectives.

### 1.1 Testing is a …

> **Testing** is the process consisting of all life cycle activities, both static and dynamic, concerned with planning, preparation and evaluation of software products and related work products to determine that they satisfy specified requirements, to demonstrate that they are fit for purpose and to detect defects.

### 1.2 Validation & Verification

- **Testing is more than a verification**
  - Another common misconception about testing is that it is only about checking correctness; that is, that the system corresponds to its requirements, user stories or other specifications.
- **Verification**
  - Confirmation by examination and through provision of objective evidence that specified requirements have been fulfilled.
- **Validation**
  - Confirmation by examination and through provision of objective evidence that the requirements for a specific intended use or application have been fulfilled.

- In every development life cycle, a part of testing is focused on verification testing and a part is focused on validation testing. Verification is concerned with evaluating a work product, component or system to determine whether it meets the requirements set.
  - In fact, verification focuses on the question, ‘Is the deliverable built according to the specification?’
- Validation is concerned with evaluating a work product, component or system to determine whether it meets the user needs and requirements.
  - Validation focuses on the question, ‘Is the deliverable fit for purpose; for example, does it provide a solution to the problem?’

| | Verification | Validation |
|---|---|---|
| Evaluates against | The requirements set (specified requirements) | The user needs and requirements (specific intended use) |
| Question it asks | ‘Is the deliverable built according to the specification?’ | ‘Is the deliverable fit for purpose; for example, does it provide a solution to the problem?’ |

---

## 2. Why is Testing Necessary?

- Testing can help to reduce the risk of failures occurring during operation, provided it is carried out in a rigorous way, including reviews of documents and other work products.
- Testing both verifies that a system is correctly built and validates that it will meet users’ and stakeholders’ needs, even though no testing is ever exhaustive.
- In some situations, testing may not only be helpful, but may be necessary to meet contractual or legal requirements or to conform to industry-specific standards, such as automotive or safety-critical systems.

### 2.1 Objectives for Testing

- **Test objective**
  - Is a reason or purpose for designing and executing a test.
- The test objectives based on the foundation syllabus are: (but these objectives are not universal. Different test viewpoints, test levels and test stakeholders can have different objectives.)
  1. To evaluate work products such as requirements, user stories, design and code by using static testing techniques, such as reviews.
  2. To verify whether all specified requirements have been fulfilled, for example, in the resulting system.
  3. To validate whether the test object is complete and works as the users and other stakeholders expect – for example, together with user or stakeholder groups.
  4. To build confidence in the level of quality of the test object, such as when those tests considered highest risk pass, and when the failures that are observed in the other tests are considered acceptable.
  5. To prevent defects.
  6. To find failures and defects; this is typically a prime focus for software testing.
  7. To provide sufficient information to stakeholders to allow them to make informed decisions, especially regarding the level of quality of the test object.
  8. To reduce the level of risk of inadequate software quality.
  9. To comply with contractual, legal or regulatory requirements or standards, and/or to verify the test object’s compliance with such requirements or standards.

### 2.2 Debugging

- **Debugging is**
  - A process of finding, analyzing and removing the causes of failures in software.
- **Testing is not debugging.**
  - While dynamic testing often locates failures which are caused by defects, and static testing often locates defects themselves, testing does not fix defects.
  - It is during debugging, a development activity, that a member of the project team finds, analyzes and removes the defect, the underlying cause of the failure.
  - After debugging, there is a further testing activity associated with the defect, which is called confirmation testing. This activity ensures that the fix does indeed resolve the failure.

```text
  TESTING                     DEBUGGING                    CONFIRMATION TESTING
  (dynamic: locates   ──►     (development activity:  ──►  (ensures the fix does
   failures;                   finds, analyzes and          indeed resolve the
   static: locates             removes the defect)          failure)
   defects)
```

---

## 3. Quality Assurance

- Many people refer to ‘doing QA’ when they are actually doing testing, and some job titles refer to QA when they really mean testing.
- The two are not the same. Quality assurance is actually one part of a larger concept, quality management, which refers to all activities that direct and control an organization with regard to quality in all aspects.
- Quality affects not only software development but also human resources (HR) procedures, delivery processes and even the way people answer the company’s telephones.
- **Quality Assurance**
  - Part of quality management focused on providing confidence that quality requirements will be fulfilled.

- Quality management consists of a number of activities, including quality assurance and quality control (as well as setting quality objectives, quality planning and quality improvement).
- Quality assurance is associated with ensuring that a company’s standard ways of performing various tasks are carried out correctly. Such procedures may be written in a quality handbook that everyone is supposed to follow.
- The idea is that if processes are carried out correctly, then the products produced will be of higher quality.
- Root cause analysis and retrospectives are used to help to improve processes for more effective quality assurance.

```text
  QUALITY MANAGEMENT
  ├── Setting quality objectives
  ├── Quality planning
  ├── Quality assurance   ◄── providing confidence that quality requirements will be fulfilled
  ├── Quality control
  └── Quality improvement
```

- Testing plays an essential supporting role in delivering quality software.
- However, testing by itself is not sufficient. Testing should be integrated into a complete, team-wide and development process-wide set of activities for quality assurance.
- Proper application of standards, training of staff, the use of retrospectives to learn lessons from defects and other important elements of previous projects, rigorous and appropriate software testing.
- All these activities above and more should be deployed by organizations to ensure acceptable levels of quality and quality risk upon release.

---

## 4. Errors, Defects and Failures

- Why does software fail? Part of the problem is that, ironically, while computerization has allowed dramatic automation of many professions, software engineering remains a human-intensive activity.
- Humans are fallible beings. So, software is fallible because humans are fallible.
- **Errors (mistake)**
  - A human action that produces an incorrect result.
- **Defects (bug, fault)**
  - An imperfection or deficiency in a work product where it does not meet its requirements or specifications.
- **Failures**
  - An event in which a component or system does not perform a required function within specified limits.

| Term | Also called | Definition |
|---|---|---|
| Error | mistake | A human action that produces an incorrect result. |
| Defect | bug, fault | An imperfection or deficiency in a work product where it does not meet its requirements or specifications. |
| Failure | — | An event in which a component or system does not perform a required function within specified limits. |

### 4.1 The chain of events

- The precise chain of events goes something like this. A developer makes an error (or mistake), such as forgetting about the possibility of inputting an excessively long string into a field on a screen.
- The developer thus puts a defect (or fault or bug) into the program, such as omitting a check on input strings for length prior to processing them.
- When the program is executed, if the right conditions exist (or the wrong conditions, depending on how you look at it), the defect may result in unexpected behavior; that is, the system exhibits a failure, such as accepting an over-long input that it should reject, with subsequent corruption of other data.

```text
  ERROR (mistake)          ──►  DEFECT (fault, bug)          ──►  FAILURE
  developer forgets that        no length check on input          over-long input accepted,
  an excessively long           strings prior to processing       other data corrupted
  string can be input                                             (when the program is executed
                                                                   under the right/wrong conditions)
```

### 4.2 Four typical scenarios (Figure 1.1)

Figure 1.1 shows four typical scenarios, the upper stream being correct requirements, design and implementation, the lower three streams showing defect introduction at some phase in the software life cycle.

**Figure 1.1 — Four typical scenarios.** Each stream runs Business Analyst → Requirement, then System Architect → Design, then Programmer → Code. A ✓ means the work product is correct; ✗ means it is incorrect.

| Scenario | Business Analyst → Requirement | System Architect → Design | Programmer → Code |
|---|---|---|---|
| 1 | Correct ✓ | Correct ✓ | Correct ✓ |
| 2 | Correct ✓ | Correct ✓ | Incorrect ✗ |
| 3 | Correct ✓ | Incorrect ✗ | Incorrect ✗ |
| 4 | Incorrect ✗ | Incorrect ✗ | Incorrect ✗ |

```text
  Business Analyst          System Architect        Programmer
  1.  ──[Correct]──►  Req ✓  ──[Correct]──►  Design ✓  ──[Correct]──►  Code ✓
  2.  ──[Correct]──►  Req ✓  ──[Correct]──►  Design ✓  ──[Incorrect]─► Code ✗
  3.  ──[Correct]──►  Req ✓  ──[Incorrect]─► Design ✗  ──[Incorrect]─► Code ✗
  4.  ──[Incorrect]─► Req ✗  ──[Incorrect]─► Design ✗  ──[Incorrect]─► Code ✗
```

Once a defect is introduced at one phase, every later work product in that stream is also incorrect.

*Source: Graham (2019)*

### 4.3 Phase containment and the cost of defects (Figure 1.2)

- The extent to which defects are removed in the phase of introduction is called phase containment.
- Phase containment is important because the cost of finding and removing a defect increases each time that defect escapes to a later life cycle phase. Multiplicative increases in cost, of the sort seen in Figure 1.2, are not unusual.

**Figure 1.2 — Multiplicative increases in cost.** A bar chart of the cost to repair a defect (y-axis), by the phase in which it is found (x-axis). The cost doubles at each later phase.

| Phase where the defect is found | Cost to repair |
|---|---|
| Requirement | 1X |
| Design | 2X |
| Code/Unit Test | 4X |
| Independent Test | 8X |
| After Release | 16X |

```text
  Cost to Repair (each █ = 1X)

  Requirement       │█                  1X
  Design            │██                 2X
  Code/Unit Test    │████               4X
  Independent Test  │████████           8X
  After Release     │████████████████  16X
```

*Source: Graham (2019)*

### 4.4 Defects, root causes and effects

- If root cause analysis is carried out for the defects found on each project, the team can improve its software development processes to avoid the introduction of similar defects in future systems.
- Through this simple process of learning from past mistakes, organizations can continuously improve the quality of their processes and their software.
- A root cause is generally an organizational issue, whereas a cause for a defect is an individual action.
- **Root cause**
  - A source of a defect such that if it is removed, the occurrence of the defect type is decreased or removed.

- The root cause can be addressed by providing additional training in interest rate calculations to the product owner, and possibly additional reviews of user stories by interest calculation experts.
- If this is done, then **incorrect interest calculations due to ambiguous user stories should be a thing of the past**.

---

## 5. Principles in Software Testing

The seven testing principles (Table 1.1, *Testing principles*):

| # | Principle | Explanation |
|---|---|---|
| 1 | **Testing shows the presence of defects, not their absence** | Testing can show that defects are present, but cannot prove that there are no defects. Testing reduces the probability of undiscovered defects remaining in the software but, even if no defects are found, testing is not a proof of correctness. |
| 2 | **Exhaustive testing is impossible** | Testing everything (all combinations of inputs and preconditions) is not feasible except for trivial cases. Rather than attempting to test exhaustively, risk analysis, test techniques and priorities should be used to focus test efforts. |
| 3 | **Early testing saves time and money** | To find defects early, both static and dynamic test activities should be started as early as possible in the software development life cycle. Early testing is sometimes referred to as ‘shift left’. Testing early in the software development life cycle helps reduce or eliminate costly changes (see Chapter 3, Section 3.1). |
| 4 | **Defects cluster together** | A small number of modules usually contains most of the defects discovered during pre-release testing, or they are responsible for most of the operational failures. Predicted defect clusters, and the actual observed defect clusters in test or operation, are an important input into a risk analysis used to focus the test effort (as mentioned in Principle 2). |
| 5 | **Beware of the pesticide paradox** | If the same tests are repeated over and over again, eventually these tests no longer find any new defects. To detect new defects, existing tests and test data are changed and new tests need to be written. (Tests are no longer effective at finding defects, just as pesticides are no longer effective at killing insects after a while.) In some cases, such as automated regression testing, the pesticide paradox has a beneficial outcome, which is the relatively low number of regression defects. |
| 6 | **Testing is context dependent** | Testing is done differently in different contexts. For example, safety-critical software is tested differently from an e-commerce mobile app. As another example, testing in an Agile project is done differently to testing in a sequential life cycle project (see Chapter 2, Section 2.1). |
| 7 | **Absence-of-errors is a fallacy** | Some organizations expect that testers can run all possible tests and find all possible defects, but Principles 2 and 1, respectively, tell us that this is impossible. Further, it is a fallacy to expect that *just* finding and fixing a large number of defects will ensure the success of a system. For example, thoroughly testing all specified requirements and fixing all defects found could still produce a system that is difficult to use, that does not fulfil the users’ needs and expectations or that is inferior compared to other competing systems. |

*Source: Graham (2019). The chapter and section references in the table point to that textbook.*
