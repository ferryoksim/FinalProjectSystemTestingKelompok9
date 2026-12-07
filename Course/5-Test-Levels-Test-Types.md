# Testing and System Implementation — Session 5: Test Levels & Types

> **About this source:** These are the Session 5 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed, and the SmartArt diagrams became lists and ASCII diagrams. Table 2.1, a rotated screenshot, is typed out as a table. Industry terms are used for test-level names (*unit testing*, *module design*); the slides say *component testing* and *detailed design*. 

**Learning outcomes:** LO-1: Explain the fundamentals of testing · LO-2: Explain the test process and types for a software project.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics:** Test levels · Test levels characteristics · Test types · Maintenance testing

---

## 1. Test Levels in Overview

- When we talk about test levels, we are looking at those activities performed with reference to development levels (such as those described in the V-model) from components to systems, or even systems of systems.
- In this session, we’ll look in more detail at the various test levels and show how they are related to other activities within the SDLC. A thorough understanding and definition of the various test levels will identify missing areas and prevent overlap and repetition.
- Sometimes we may wish to introduce deliberate overlap to address specific risks. Understanding whether we want overlaps and removing the gaps will make the test levels more complementary, leading to more effective and efficient testing.

- While the specific test levels required for – and planned for – a particular project can vary, good practice in testing suggests that each test level has the following clearly identified:
  - Specific test objectives for the test level.
  - The test basis, the work product(s) used to derive the test conditions and test cases.
  - The test object (that is, what is being tested such as an item, build, feature or system under test).
  - The typical defects and failures that we are looking for at this test level.
  - Specific approaches and responsibilities for this test level.
- **Test case is**
  - A set of preconditions, inputs, actions (where applicable), expected results and postconditions, developed based on test conditions.

- **Test environment is**
  - An environment containing hardware, instrumentation, simulators, software tools and other support elements needed to conduct a test.
- One additional aspect is that each test level needs a test environment. Sometimes an environment can be shared by more than one test level: in other situations, a particular environment is needed.
  - For example, acceptance testing should have a test environment that is as similar to production as is possible or feasible.
  - In unit testing, developers often just use their development environment. In system testing, an environment may be needed with particular external connections, for example.

### 1.1 The four test levels

There are four (4) levels in testing that have been mentioned before:

```text
  4. Acceptance Testing    ▲
  3. System Testing        │  from the smallest test object (units)
  2. Integration Testing   │  up to the whole system and its use
  1. Unit Testing          │
```

---

## 2. Test Levels Characteristics

### 2.1 What is Unit Testing?

- **Unit testing (module testing) is**
  - The testing of individual hardware or software components.
- Unit testing, also known as module testing, searches for defects in, and verifies the functioning of, software items (for example modules, programs, objects, classes, etc.) that are separately testable.
- Unit tests are typically based on the requirements and module design specifications applicable to the component under test, as well as the code itself and everything related to the databases.

> Note: The slides call this level *component testing* (also known as unit or module testing).

### 2.2 What is Integration Testing?

- **Integration testing is a**
  - Testing performed to expose defects in the interfaces and in the interactions between integrated components or systems.
- Integration testing tests interfaces between components and interactions of different parts of a system such as an operating system, file system and hardware or interfaces between systems.
- Integration tests are typically based on the software and system design (both high-level and low-level), the system architecture (especially the relationships between components or objects) and the workflows or use cases by which the stakeholders will employ the system.
- There may be more than one level of integration testing and it may be carried out on test objects of varying size.
- For example:
  - Component integration testing tests the interactions between software components and is done after unit testing.
  - System integration testing tests the interactions between different systems, packages and microservices, and may be done after system testing.

```text
  Unit testing ──► Component integration testing ──► System testing ──► System integration testing
                   (interactions between software                       (interactions between different
                    components)                                          systems, packages, microservices)
```

### 2.3 What is System Testing?

- **System testing is**
  - Testing an integrated system to verify that it meets specified requirements. In practice, system testing is often also about validation that the system is suitable for its intended users, as well as verifying against any type of requirement.
- System testing is concerned with the behavior of the whole system/product as defined by the scope of a development project or product. The focus is on end-to-end tasks that the system should perform, including non-functional aspects, such as performance. In some systems, the quality of the data may be of critical importance, so there would be a focus on data quality.

### 2.4 What is Acceptance Testing?

- **Acceptance testing is**
  - Formal testing with respect to user needs, requirements, and business processes conducted to determine whether or not a system satisfies the acceptance criteria and to enable the user, customers or other authorized entity to determine whether or not to accept the system.
- Although defects are found at this level, that is not the main aim of acceptance testing. The focus is on
  - Validation, the use of the system for real, how suitable the system is to be put into production or actual use by its intended users.
  - Regulatory and legal requirements, and conformance to standards may also be checked in acceptance testing.

#### 2.4.1 Forms of Acceptance Testing

Acceptance testing is quite a broad category, and it comes in several different flavors or forms. We will look at four of these:

1. **User acceptance testing** is exactly what it says. It is acceptance testing done by (or on behalf of) users, that is, end-users.
2. **Operational acceptance testing** focuses on operations and may be performed by system administrators.
3. **Contractual acceptance testing** is conducted to verify whether a system satisfies its contractual requirements.
4. **Regulatory acceptance testing** is focused on ensuring that the system conforms to government, legal or safety regulations.
5. **Alpha testing** is simulated or actual operational testing conducted in the developer’s test environment, by roles outside the development organization.
6. **Beta testing (field testing)** is simulated or actual operational testing conducted at an external site, by roles outside the development organization.

> Note: The slide says "four of these" but lists six. Items 1–4 are the four forms; alpha and beta testing are added at the end.

| | Alpha testing | Beta testing (field testing) |
|---|---|---|
| Where | In the developer’s test environment | At an external site |
| By whom | Roles outside the development organization | Roles outside the development organization |

### 2.5 Characteristics of Test Levels (Table 2.1)

**Table 2.1 — Test level characteristics.** For each of the four test levels, the table gives the objectives, test basis, test objects, and typical defects and failures.

| Characteristic | Unit testing | Integration testing | System testing | Acceptance testing |
|---|---|---|---|---|
| **Objectives** | reduce risk; verify functional and non-functional behaviour; build confidence in components; find defects; prevent defects to higher levels | reduce risk; verify functional and non-functional behaviour; build confidence in interfaces; find defects; prevent defects to higher levels | reduce risk; verify functional and non-functional behaviour; validate completeness, works as expected; build confidence in whole system; find defects; prevent defects to higher levels | establish confidence in whole system and its use; validate completeness, works as expected; verify functional and non-functional behaviour |
| **Test basis** | module design; code; data models; component specifications | software/system design; sequence diagrams; interface and communication protocol specs; use cases; architecture (component or system); workflows; external interface definitions | requirement specs (functional and non-functional); risk analysis reports; use cases; epics and user stories; models of system behaviour; state diagrams; system and user manuals | business processes; user, business, system requirements; regulations, legal contracts and standards; use cases; documentation; installation procedures; risk analysis |
| **Test objects** | components, units, modules; code; data structures; classes; database models | subsystems; databases; infrastructure; interfaces; APIs; microservices | applications; hardware/software; operating systems; system under test; system configuration and data | system under test (SUT); system configuration and data; business processes; recovery systems; operation and maintenance processes; forms; reports; existing and converted production data |
| **Typical defects and failures** | wrong functionality; data flow problems; incorrect code/logic | data problems; inconsistent message structure (SIT); timing problems; interface mismatch; communication failures; incorrect assumptions; not complying with regulations (SIT) | incorrect calculations; incorrect or unexpected behaviour; incorrect data/control flows; cannot complete end-to-end tasks; does not work in production environment(s); not as described in manuals/documentation | system workflows do not meet business or user needs; business rules not correct; contractual or regulatory problems; non-functional failures (performance, security) |

(SIT = system integration testing.)

*Source: Graham (2019). The original table's column says "Component testing", and its test basis says "detailed design".*

---

## 3. Test Types in Overview

### 3.1 Overview

- We’ll discuss tests that focus on the functionality of a system, which informally is testing what the system does. We’ll also discuss tests that focus on non-functional attributes of a system, which informally is testing how well the system does what it does.
- The test types discussed here can involve the development and use of a model of the software or its behaviors.
  - Such models can occur in structural testing when we use control flow models or menu structure models.
  - Such models in non-functional testing can involve performance models, usability models and security threat models.
  - They can also arise in functional testing, such as the use of process flow models, state transition models or plain language specifications.
- Test types are introduced as a means of clearly defining the objective of a certain test level for a program or project. We need to think about different types of testing because testing the functionality of the component or system may not be sufficient at each level to meet the overall test objectives.
- Focusing the testing on a specific test objective and, therefore, selecting the appropriate type of test, helps make it easier to make and communicate decisions about test objectives.

### 3.2 What is Test Type?

- **Test type is**
  - A group of test activities based on specific test objectives aimed at specific characteristics of a component or system.
- A test type is focused on a particular test objective, which could be the testing of a function to be performed by the component or system; a non-functional quality characteristic, such as reliability or usability; the structure or architecture of the component or system; or related to changes, that is, confirming that defects have been fixed (confirmation testing, or re-testing) and looking for unintended changes (regression testing).
- Depending on its objectives, testing will be organized differently.

There are four (4) test types that will be discussed:

1. Functional Testing
2. Non-Functional Testing
3. White-Box Testing
4. Change-Related Testing

### 3.3 Objectives

Typical objectives of test types may include:

1. Evaluating functional quality, for example whether a function or feature is complete, correct and appropriate.
2. Evaluating non-functional quality characteristics, for example reliability, performance efficiency, security, compatibility and usability.
3. Evaluating whether the structure or architecture of the component or system is correct, complete and as specified.
4. Evaluating the effects of changes, looking at both the changes themselves (for example defect fixes) and also the remaining system to check for any unintended side-effects of the change.

| Test type | Informally | Typical objective |
|---|---|---|
| Functional testing | What the system does | Evaluating functional quality (complete, correct, appropriate) |
| Non-functional testing | How well the system does what it does | Evaluating non-functional quality characteristics (reliability, performance efficiency, security, compatibility, usability) |
| White-box testing | What happens inside the box | Evaluating whether the structure or architecture is correct, complete and as specified |
| Change-related testing | Testing of changes | Evaluating the effects of changes (the change itself and unintended side-effects) |

---

## 4. Functional Testing

### 4.1 What is Functional Testing?

- **Functional testing is**
  - Testing conducted to evaluate the compliance of a component or system with functional requirements.
- The function of a system is what it does. This is typically described in work products such as business requirements specifications, functional specifications, use cases, epics or user stories.
- There may be some functions that are assumed to be provided that are not documented. They are also part of the requirements for a system, though it is difficult to test against undocumented and implicit requirements.
- Functional testing is done at all test levels.
- Functional testing considers the specified behavior and is often also referred to as black-box testing (specification-based testing).
- This is not entirely true, since black-box testing also includes non-functional testing. Functional testing can also be done focusing on suitability, interoperability testing, security, accuracy and compliance.
  - Security testing, for example, investigates the functions (for example a firewall) relating to detection of threats, such as viruses, from malicious outsiders.
- Testing of functionality could be done from different perspectives, the two main ones being requirements-based or business-process-based.

### 4.2 Requirements-based vs Business-process-based

- Requirements-based testing uses a specification of the functional requirements for the system as the basis for designing tests.
  - We should prioritize the requirements based on risk criteria (if this is not already done in the specification) and use this to prioritize the tests. This will ensure that the most important and most critical tests are included in the testing effort.
- Business-process-based testing uses knowledge of the business processes.
  - Business processes describe the scenarios involved in the day-to-day business use of the system. They also take the business processes as a starting point, although they start from tasks to be performed by users. Use cases are a very useful basis for test cases from a business perspective.

| | Requirements-based testing | Business-process-based testing |
|---|---|---|
| Basis for tests | A specification of the functional requirements | Knowledge of the business processes (day-to-day business use scenarios) |
| Key practice | Prioritize requirements on risk criteria and use this to prioritize the tests | Start from tasks to be performed by users; use cases are a very useful basis |

---

## 5. Non-Functional Testing

- **Non-Functional testing is**
  - Testing conducted to evaluate the compliance of a component or system with non-functional requirements.
- This test type is the testing of the quality characteristics, or non-functional attributes of the system (or component or integration group).
- Here we are interested in how well or how fast something is done. We are testing something that we need to measure on a scale of measurement, for example: time to respond.
- Non-functional testing, as functional testing, is performed at all test levels. Non-functional testing includes, but is not limited to, performance testing, load testing, stress testing, usability testing, maintainability testing, reliability testing, portability testing and security testing.
- It is the testing of how well the system works.
- Ideally, non-functional testing involves tests that quantifiably measure characteristics of the systems and software.
  - For example, in performance testing we can measure transaction throughput, resource utilization and response times.
- Generally, non-functional testing defines expected results in terms of the external behavior of the software. This means that we typically use black-box test techniques to define the stress conditions for performance tests, and equivalence partitioning to identify types of devices for compatibility testing, or to identify user groups for usability testing.
- Non-Functional testing is done at all test levels.

---

## 6. White-Box Testing

- **White-box testing is**
  - Testing based on an analysis of the internal structure of the component or system.
- White-box testing is also referred to as structural testing or glass-box because we are interested in what is happening inside the box.
- White-box testing is most often used as a way of measuring the thoroughness of testing through the coverage of a set of structural elements or coverage items.
- It can occur at any test level, although it is true to say that it tends to be mostly applied at unit testing and component integration testing, and generally is less likely at higher test levels, except for business process testing.
- Special skills or knowledge may be needed for white-box testing, such as knowledge of the code (to interpret coverage tool results) or how data is stored (for database queries).
- White-Box testing is done at all test levels.

```text
  BLACK-BOX (functional / specification-based)      WHITE-BOX (structural / glass-box)
  ┌──────────────┐                                  ┌──────────────┐
  │██████████████│  input ──► ? ──► output           │ if … then …  │  look inside: code structure,
  │██████████████│  test against the specified        │ loop … end   │  measure coverage of structural
  └──────────────┘  behavior                          └──────────────┘  elements / coverage items
```

---

## 7. Change-Related Testing

### 7.1 Overview

- The final test type is the testing of changes. This category is slightly different to the others because if you have made a change to the software, you will have changed the way it functions, how well it functions (or both) and its structure.
- However, we are looking here at the specific types of tests relating to changes, even though they may include all of the other test types. There are two things to be particularly aware of when changes are made:
  - the change itself,
  - any other effects of the change.
- There are two (2) types of change-related testing:
  - Confirmation testing
  - Regression testing
- Both confirmation testing and regression testing are done at all test levels.

### 7.2 Confirmation Testing

- **Confirmation testing (re-testing) is**
  - A dynamic testing conducted after fixing defects with the objective to confirm that failures caused by those defects do not occur anymore.
- When a test fails and we determine that the cause of the failure is a software defect, the defect is reported and we can expect a new version of the software that has had the defect fixed.
- When doing confirmation testing, it is important to ensure that steps leading up to the failure are carried out in exactly the same way as described in the defect report, using the same inputs, data and environment, and possibly extending beyond the test to ensure that the change has indeed fixed all of the problems due to the defect.

### 7.3 Regression Testing

- **Regression testing is**
  - A testing of a previously tested component or system following modification to ensure that defects have not been introduced or have been uncovered in unchanged areas of the software as a result of the changes made.
- Like confirmation testing, regression testing involves executing test cases that have been executed before. The difference is that, for regression testing, the test cases probably passed the last time they were executed.
- More specifically, the purpose of regression testing is to make sure that modifications in the software or the environment have not caused unintended adverse side effects and that the system still meets its requirements.

| | Confirmation testing (re-testing) | Regression testing |
|---|---|---|
| Looks at | The change itself (the defect fix) | Any other effects of the change (unchanged areas) |
| Re-runs | The test that failed, in exactly the same way as in the defect report | Test cases that probably passed the last time they were executed |
| Goal | Confirm that failures caused by the fixed defects do not occur anymore | Make sure modifications have not caused unintended adverse side effects and the system still meets its requirements |

```text
  test fails ──► defect reported ──► defect fixed (new version)
                                             │
                     ┌───────────────────────┴───────────────────────┐
                     ▼                                               ▼
           CONFIRMATION TESTING                              REGRESSION TESTING
           re-run the failed test exactly                    re-run previously passed tests
           ── is the defect really fixed?                    ── did the change break anything else?
```

---

## 8. Maintenance Testing

### 8.1 Overview

- Once deployed, a system is often in service for years or even decades. Testing that is executed during this life cycle phase is called maintenance testing. Maintenance testing, along with the entire process of maintenance releases, should be carefully planned.
- Maintenance testing includes any type of testing of changes to an existing, operational system, whether the changes result from modifications, migration or retirement of the software or system.
- **Maintenance testing is**
  - Testing the changes to an operational system or the impact of a changed environment to an operational system.

### 8.2 Triggers for Maintenance

- Maintenance testing is done on an existing operational system.
- There are three (3) possible triggers for maintenance testing:
  - modifications
  - migration
  - retirement.

### 8.3 Impact Analysis and Regression Testing

- Maintenance testing usually consists of two parts: testing the changes & regression tests to show that the rest of the system has not been affected by the maintenance work.
- A major and important activity within maintenance testing is impact analysis. During impact analysis, together with stakeholders, a decision is made on what parts of the system may be unintentionally affected and therefore need more extensive regression testing. Risk analysis will help to decide where to focus regression testing.
- **Impact analysis is**
  - The identification of all work products affected by a change, including an estimate of the resources needed to accomplish the change.

```text
  TRIGGER (modification / migration / retirement)
        │
        ▼
  IMPACT ANALYSIS ── which parts may be unintentionally affected? (with stakeholders, guided by risk analysis)
        │
        ├──► test the changes
        └──► regression tests on the affected rest of the system
```
