# Testing and System Implementation — Session 6: Test Techniques & Design

> **About this source:** These are the Session 6 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed. The SmartArt diagrams and the textbook screenshots (Figure 4.1, Tables 4.1–4.7, Figure 4.2) became Markdown tables and ASCII diagrams. Industry terms are used for test-level names (*unit testing*, *module design*); the slides say *component testing* and *detailed design*. 

**Learning outcomes:** LO-2: Explain the test process and types for a software project · LO-3: Apply the testing design plan and tools to the testing process.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics (as listed on the slides):** Choosing test techniques · Categories of test techniques · White-box test techniques · Experience-based test techniques · Black-box test techniques · Elements of Testware · Test Case

---

## 1. Overview

- In this session we will look at the different types of test techniques, how they are used, how they differ and the factors to consider when choosing a test technique.
- The three types or categories are distinguished by their primary source:
  - a description of what the system should do (for example requirements, user stories, etc.),
  - the structure of the system or component, or
  - a person’s experience.
- All categories are useful and the three are complementary.
- The purpose of a test technique is to identify:
  - test conditions
  - test cases
  - test data

---

## 2. Choosing Test Techniques

### 2.1 How Do We Choose Test Techniques?

- Which technique is best? This is the wrong question! Each technique is good for certain things, and not as good for other things.
  - For example, one of the benefits of white-box techniques is that they can find things in the code that are not supposed to be there.
  - However, if there are parts of the specification that are missing from the code, black-box techniques can find that.
  - If there are things missing both from the specification and from the code, then only experience-based techniques would find them.

| What is wrong | Which technique category finds it |
|---|---|
| Things in the code that are not supposed to be there | White-box techniques |
| Parts of the specification that are missing from the code | Black-box techniques |
| Things missing both from the specification and from the code | Only experience-based techniques |

### 2.2 Factors that Influence Test Techniques

The factors that influence the decision about which technique to use are:

1. **Type of component or system.** The type of component will influence the choice of techniques.
2. **Component or system complexity.** More complex components or systems are likely to have more defects, and defects may be harder to find.
3. **Regulatory standards.** Some industries have regulatory standards or guidelines that govern the test techniques used.
4. **Customer or contractual requirements.** Sometimes contracts specify particular test techniques to use.
5. **Risk levels and risk types.** The greater the risk level, the greater the need for more thorough, formal testing.
6. **Test objectives.** If the test objective is simply to gain confidence that the software will cope with typical operational tasks, then use cases would be a sensible approach.

---

## 3. Test Techniques' Categories

- There are many different types of software test techniques, each with its own strengths and weaknesses. Each individual technique is good at finding particular types of defect and relatively poor at finding other types.
  - For example, a technique that explores the upper and lower limits of a single input range is more likely to find boundary value defects than those associated with combinations of inputs.
- Similarly, testing performed at different stages in the software development life cycle will find different types of defects.
- In this session we look at dynamic test techniques, which are subdivided into three more categories: black-box, white-box and experience-based.

**Figure 4.1 — Test techniques.** A tree of the test technique categories (Source: Graham, 2019).

```text
  TEST TECHNIQUES
  ├── Static
  │   ├── Informal Reviews
  │   ├── Walkthroughs
  │   ├── Technical Reviews
  │   └── Inspection
  └── Dynamic
      ├── Structure-based (white-box)
      │   ├── Statement
      │   └── Decision
      ├── Experience-based
      │   ├── Error Guessing
      │   └── Exploratory Testing
      └── Specification-based (black-box)
          ├── Equivalence Partitioning
          ├── Boundary Value Analysis
          ├── Decision Table Testing
          ├── State Transition Testing
          └── Use Case Testing
```

### 3.1 Black-box Techniques

- **Black-box technique is**
  - A procedure to derive and/or select test cases based on an analysis of the specification, either functional or non-functional, of a component or system, without reference to its internal structure.
- They are called black-box because they view the software as a black box with inputs and outputs, but they have no knowledge of how the system or component is structured inside the box. In essence, the tester is concentrating on what the software does, not how it does it.
- Black-box test techniques are appropriate at all levels of testing (unit testing through to acceptance testing) where a specification or other test basis exists.
- Common characteristics of black-box test techniques include the following:
  - Test conditions, test cases and test data are derived from a test basis that may include software requirements, specifications, use cases and user stories.
  - Test cases may be used to detect gaps between the requirements and the implementation of the requirements, as well as deviations from the requirements.
  - Coverage is measured based on the items tested in the test basis and the technique applied to the test basis.

### 3.2 White-box Techniques

- **White-box test technique is**
  - A procedure to derive and/or select test cases based on an analysis of the internal structure of a component or system.
- White-box test techniques are also dynamic rather than static. They use the internal structure of the software to derive test cases. They are commonly called white-box or glass-box techniques (implying you can see into the system/box) since they require knowledge of how the software is implemented, that is, how it works.
  - For example, a structural technique may be concerned with exercising loops in the software. Different test cases may be derived to exercise the loop once, twice and many times. This may be done regardless of the functionality of the software.
- White-box test techniques can also be used at all levels of testing. Developers use white-box techniques in unit testing and component integration testing.
- Common characteristics of white-box test techniques include the following:
  - Test conditions, test cases and test data are derived from a test basis that may include code, software architecture, module design or any other source of information regarding the structure of the software.
  - Coverage is measured based on the items tested within a selected structure, for example the code statements, the decisions, the interfaces, the menu structure or any other identified structural element.
  - White-box test techniques determine the path through the software that either was taken or that you want to be taken, and this is determined by specific inputs to the software.

### 3.3 Experience-based Test Techniques

- **Experience-based test technique is**
  - A procedure to derive and/or select test cases based on the tester’s experience, knowledge and intuition.
- In experience-based test techniques, people’s knowledge, skills and background are a prime contributor to the test conditions, test cases and test data.
- The experience of both technical and business people is important, as they bring different perspectives to the test analysis and design process.
- Due to previous experience with similar systems, they may have insights into what could go wrong, which is very useful for testing.
- All experience-based test techniques have the common characteristic that they are based on human knowledge and experience, both of the system itself (including the knowledge of users and stakeholders) and of likely defects.
- Test cases are therefore derived in a less systematic way, but may be more effective.
- Experience-based test techniques are used to complement black-box and white-box techniques, and are also used when there is no specification, or if the specification is inadequate or out-of-date.
- This may be the only type of technique used for low-risk systems, but this approach may be particularly useful under extreme time pressure.

| | Black-box | White-box | Experience-based |
|---|---|---|---|
| Primary source | A description of what the system should do (specification) | The internal structure of the system or component | A person’s experience, knowledge and intuition |
| Test basis | Requirements, specifications, use cases, user stories | Code, software architecture, module design, other structural information | Knowledge of the system and of likely defects |
| Coverage measured on | Items tested in the test basis | Items tested within a selected structure (statements, decisions, interfaces…) | — |
| Test levels | All levels | All levels (developers: unit and component integration testing) | Complements the other two; used when specifications are missing or poor |

---

## 4. Black-box Test Techniques

The four (4) black-box test techniques we will cover in detail are:

1. Equivalence partitioning
2. Boundary value analysis
3. Decision table testing
4. State transition testing

(Use case testing, the fifth specification-based technique in Figure 4.1, is covered at the end of this section.)

### 4.1 Equivalence Partitioning

- **Equivalence partitioning (partition testing) is**
  - A black-box test technique in which test cases are designed to exercise equivalence partitions by using one representative member of each partition.
- Equivalence partitioning (EP) is a good all-round black-box test technique. It can be applied at any level of testing and is often a good technique to use first. It is a commonsense approach to testing, so much so that most testers practice it informally even though they may not realize it.
- The idea behind the technique is to divide (that is, to partition) a set of test conditions into groups or sets where all elements of the set can be considered the same, so the system should handle them equivalently, hence ‘equivalence partitioning’.
- The EP technique then requires that we need test only one condition from each partition. This is because we are assuming that all the conditions in one partition will be treated in the same way by the software.
  - For example, if one condition in a partition works, we assume all the conditions in that partition will work, and so there is little point in testing any of these others, and vice versa.
- Of course, these are simplifying assumptions that may not always be right, but if we write them down, at least it gives other people the chance to challenge the assumptions we have made and hopefully help to identify better partitions.

#### Example: savings account interest

- For example, a savings account in a bank earns a different rate of interest depending on the balance in the account. To test the software that calculates the interest due, we can identify the ranges of balance values that earn the different rates of interest.
  - If a balance in the range $0 up to $100 has a 3% interest rate, a balance over $100 and up to $1,000 has a 5% interest rate, and balances of $1,000 and over have a 7% interest rate, we would initially identify three valid equivalence partitions and one invalid partition as shown below.

```text
  Invalid partition │ Valid (for 3% interest) │ Valid (for 5%)        │ Valid (for 7%)
  ─────────────────┼─────────────────────────┼───────────────────────┼────────────────
            −$0.01 │ $0.00           $100.00 │ $100.01       $999.99 │ $1,000.00 ...
```

- Notice that we have identified four partitions here, even though the specification only mentions three. This illustrates that not only do testers test what is in our specification, but they also need to think about things that have not been specified.
  - When designing the test cases for this software we would ensure that the three valid equivalence partitions are each covered once, and we would also test the invalid partition at least once.
- Note that when we say a partition is invalid, it does not mean that it represents a value that cannot be entered by a user, it just means that it is not one of the expected inputs for this particular field.
  - The software should correctly handle values from the invalid partition, by replying with an error message such as ‘Balance must be at least $0.00’.

### 4.2 Boundary Value Analysis

- **Boundary value analysis is**
  - A black-box test technique in which test cases are designed based on boundary values.
- Boundary value analysis (BVA) is based on testing at the boundaries between partitions that are ordered, such as a field with numerical input or an alphabetical list of values in a menu.

#### Example: printer copies (1 to 99)

- As an example, consider a printer that has an input option of the number of copies to be made, from 1 to 99.
  - To apply BVA, we will take the minimum and maximum (boundary) values from the valid partition (1 and 99 in this case) together with the first or last value respectively in each of the invalid partitions adjacent to the valid partition (0 and 100 in this case).
    - In this example we would have three EP tests (one from each of the three partitions) and four boundary value tests.

```text
     Invalid    │        Valid         │   Invalid
  ──────────────┼──────────────────────┼──────────────
             0  │ 1                99  │ 100
             ▲    ▲                 ▲    ▲
             └────┴── 4 boundary ───┴────┘
                      value tests: 0, 1, 99, 100
```

| Partition | EP test (one representative) | Boundary value tests |
|---|---|---|
| Invalid (below 1) | one value ≤ 0 | 0 |
| Valid (1–99) | one value from 1–99 | 1, 99 |
| Invalid (above 99) | one value ≥ 100 | 100 |
| **Total** | **3 EP tests** | **4 boundary value tests** |

#### Back to the savings account interest example

Recall the partitions: invalid (below $0.00), valid for 3% ($0.00–$100.00), valid for 5% ($100.01–$999.99), valid for 7% ($1,000.00 and over).

```text
  Invalid partition │ Valid (for 3% interest) │ Valid (for 5%)        │ Valid (for 7%)
  ─────────────────┼─────────────────────────┼───────────────────────┼────────────────
            −$0.01 │ $0.00           $100.00 │ $100.01       $999.99 │ $1,000.00 ...
```

- By applying BVA we will have six tests for boundary values. The testing did hit one of the boundary values ($100) though it was more by accident than design.
- If we consider all of our tests for both EP and BVA, the techniques give us a total of ten tests, we are still considerably more efficient as well as being over three times more effective compared to making it informally.

| Technique | Tests | Count |
|---|---|---|
| EP | one value from each of the 4 partitions (invalid, 3%, 5%, 7%) | 4 |
| BVA | −$0.01, $0.00, $100.00, $100.01, $999.99, $1,000.00 | 6 |
| **Total** | | **10** |

- A good way to represent the valid and invalid partitions and boundaries is in a table such as Table 4.1.
- By showing the values in the table, we can see that no maximum has been specified for the 7% interest rate. We would now want to know what the maximum value is for an account balance, and we have called it $Max to remind ourselves to investigate this.

**Table 4.1 — Equivalence partitions and boundaries**

| Test conditions | Valid partitions | Invalid partitions | Valid boundaries | Invalid boundaries |
|---|---|---|---|---|
| Balance in account | $0.00 – $100.00; $100.01 – $999.99; $1,000.00 – $Max | < $0.00; > $Max; non-integer (if balance is an input field) | $0.00; $100.00; $100.01; $999.99; $1,000.00; $Max | −$0.01; $Max + 0.01 |
| Interest rates | 3%; 5%; 7% | Any other value; Non-integer; No interest calculated | Not applicable | Not applicable |

### 4.3 Why Do Both EP & BVA?

- Technically, because every boundary is in some partition, if you did only BVA you would also have tested every equivalence partition.
- However, this approach may cause problems if that value fails – was it only the boundary value that failed or did the whole partition fail? Also by testing only boundaries we would probably not give the users much confidence as we are using extreme values rather than normal values.
- If your goal is the most thorough approach, then follow the procedure of testing valid partitions first, then invalid partitions, then valid boundaries and finally invalid boundaries.
- However, if you are under time pressure (and who isn’t?), then you can’t test as much as you would like.
- While BVA complements EP testing, relying only on boundary values can cause confusion and may not provide sufficient confidence in the product’s quality.
- A balanced approach—starting with partitions and progressing to boundaries—is the most thorough way. When time is limited, prioritize tests strategically based on risks and constraints.

```text
  MOST THOROUGH ORDER
  1. valid partitions ──► 2. invalid partitions ──► 3. valid boundaries ──► 4. invalid boundaries
```

### 4.4 Decision Table Testing

- **Decision table testing is**
  - A black-box test technique in which test cases are designed to execute the combinations of inputs and/or stimuli (causes) shown in a decision table.
- The techniques of EP and BVA are often applied to specific situations or inputs. The other two specification-based techniques, decision table testing and state transition testing, are more focused on business logic or business rules.
- A decision table is a good way to deal with combinations of things. This technique is sometimes also referred to as a ‘cause-effect’ table. The reason for this is that there is an associated logic diagramming technique called ‘cause-effect graphing’ which was sometimes used to help derive the decision table.
- Decision tables provide a systematic way of stating complex business rules, which is useful for developers as well as for testers.
- Decision tables can be used in test design whether or not they are used in development, as they help testers explore the effects of combinations of different inputs and other software states that must correctly implement business rules. Helping the developers do a better job can also lead to better relationships with them.

#### Using Decision Tables for Test Design: the loan application example

- The first task is to identify a suitable function or subsystem that has a behavior which reacts according to a combination of inputs or events. It is better to deal with large numbers of conditions by dividing them into subsets and dealing with the subsets one at a time.
- Take an example of a loan application, where you can enter the amount of the monthly repayment or the number of years you want to take to pay it back (the term of the loan). If you enter both, we assume that the system will make a compromise between the two if they conflict. (see Table 4.2)

**Table 4.2 — Empty decision table**

| Conditions | Rule 1 | Rule 2 | Rule 3 | Rule 4 |
|---|---|---|---|---|
| Repayment amount has been entered | | | | |
| Term of loan has been entered | | | | |

- Next, we will identify all of the combinations of True and False. With two conditions, each of which can be True or False, we will have four combinations.
  - Note that if we have three things to combine, we will have eight combinations, with four things, there are 16, etc. This is why it is good to tackle small sets of combinations at a time.
- The next step (at least for this example) is to identify the correct outcome for each combination. In this example, we can enter one or both of the two fields.
  - Each combination is sometimes referred to as a rule. In this example, we are using Y for the actions which should occur and leaving it blank if that action should not occur.

| Conditions | Rule 1 | Rule 2 | Rule 3 | Rule 4 |
|---|---|---|---|---|
| Repayment amount has been entered | T | T | F | F |
| Term of loan has been entered | T | F | T | F |

```text
  Number of combinations (rules) = 2 ^ (number of True/False conditions)
  2 conditions → 4      3 conditions → 8      4 conditions → 16
```

- At this point, we may now realize that we had not thought about what happens if the customer doesn’t enter anything in either of the two fields. The table has highlighted a combination that was not mentioned in the specification for this example. We could assume that this combination should result in an error message, so we need to add another action.
  - Suppose we change our example slightly, so that the customer is not allowed to enter both repayment and term. (Table 4.6)

**Table 4.6 — Decision table with changed outcomes** (customer may not enter both repayment and term)

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 |
|---|---|---|---|---|
| **Conditions** | | | | |
| Repayment amount has been entered | T | T | F | F |
| Term of loan has been entered | T | F | T | F |
| **Actions/Outcomes** | | | | |
| Process loan amount | | Y | | |
| Process term | | | Y | |
| Error message | Y | | | Y |

- You might notice now that there is only one Yes in each column (see Table 4.6), that is, our actions are mutually exclusive: only one action occurs for each combination of conditions. We could represent this in a different way by listing the actions in the cell of one row, as shown in Table 4.7.
- The final step of this technique is to write test cases to exercise each of the four rules in our table.

**Table 4.7 — Decision table with outcomes in one row**

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 |
|---|---|---|---|---|
| **Conditions** | | | | |
| Repayment amount has been entered | T | T | F | F |
| Term of loan has been entered | T | F | T | F |
| **Actions/Outcomes** | | | | |
| Result | Error message | Process loan amount | Process term | Error message |

### 4.5 State Transition Testing

- **State transition testing is**
  - A black-box test technique using a state transition diagram or state table to derive test cases to evaluate whether the test item successfully executes valid transitions and blocks invalid transitions.
- State transition testing is used where some aspect of the system can be described in what is called a ‘finite state machine’.
- This simply means that the system can be in a limited (finite) number of different states, and the transitions from one state to another are determined by the rules of the ‘machine’.
  - This is the model on which the system and the tests are based. Any system where you get a different output for the same input is a finite state system.

A state transition model has four basic parts:

1. The states that the software may occupy (open/closed or funded/insufficient funds).
2. The transitions from one state to another (not all transitions are allowed).
3. The events that cause a transition (closing a file or withdrawing money).
4. The actions that result from a transition (an error message or being given your cash).

#### Example: entering a PIN (Figure 4.2)

Figure 4.2 shows an example of entering a PIN to a bank account. The states are shown as circles, the transitions as lines with arrows and the events as the text near the transitions.

**Figure 4.2 — State diagram for PIN entry** (Source: Graham, 2019)

```text
  (start)
     │ card inserted
     ▼
  (wait for PIN) ──enter PIN──► (1st try) ──PIN not OK──► (2nd try) ──PIN not OK──► (3rd try) ──PIN not OK──► (eat card)
                                    │                         │                         │
                                    │ PIN OK                  │ PIN OK                  │ PIN OK
                                    └─────────────────────────┴────────────┬────────────┘
                                                                           ▼
                                                                  (access to account)
```

| Current state | Event | Next state |
|---|---|---|
| start | card inserted | wait for PIN |
| wait for PIN | enter PIN | 1st try |
| 1st try | PIN OK | access to account |
| 1st try | PIN not OK | 2nd try |
| 2nd try | PIN OK | access to account |
| 2nd try | PIN not OK | 3rd try |
| 3rd try | PIN OK | access to account |
| 3rd try | PIN not OK | eat card |

- Test conditions can be derived from the state diagram in various ways. Each state can be noted as a test condition, as can each transition.
- Tests can be designed to cover a typical sequence of states, to visit all states, to exercise every transition, to exercise specific transition sequences, or to test invalid transitions.
- One of the advantages of the state transition technique is that the model can be as detailed or as abstract as you need it to be.
  - Where a part of the system is more important (that is, requires more testing) a greater depth of detail can be modelled.
  - Where the system is less important (requires less testing), the model can use a single state to signify what would otherwise be a series of different states.

### 4.6 Use Case Testing

- **Use case testing is**
  - A black-box test technique in which test cases are designed to execute scenarios of use cases.
- Use case testing is a technique that helps us identify test cases that exercise the whole system on a transaction by transaction basis from start to finish.
- A use case is a description of a particular use of the system by an actor. Each use case describes the interactions the actor has with the subject, in order to achieve a specific task. Use cases are a sequence of steps that describe the interactions between the actor and the subject.
- Use cases can uncover integration defects, that are caused by the incorrect interaction between different components. Used in this way, the actor may be something that the system interfaces to such as a communication link or subsystem.

---

## 5. White-box Test Techniques

- White-box test techniques serve two purposes: coverage measurement and structural test case design.
- White-box test techniques used to design tests are a good way of generating additional test cases that are different from existing tests.
- They can help ensure more breadth of testing, in the sense that test cases that achieve 100% coverage in any measure will be exercising all parts of the software from the point of view of the items being covered.
- **Coverage is**
  - Coverage measures the amount of testing performed by a set of tests that may have been derived in a different way, for example using black-box techniques. Wherever we can count things and can tell whether or not each of those things has been tested by some test, then we can measure coverage.

### 5.1 White-box Test Design

- If you are aiming for a given level of coverage (say 95%) but you have not reached your target (for example you only have 87% so far), then additional test cases can be designed with the aim of exercising some or all of the structural elements not yet reached. This is white-box or structure-based test design.
- These new tests are then run through the instrumented code and a new coverage measure is calculated. This is repeated until the required coverage measure is achieved. Ideally all the tests ought to be run again on the un-instrumented code.

```text
  run tests on instrumented code ──► measure coverage ──► target reached (e.g. 95%)? ──yes──► re-run all tests on
          ▲                                                    │ no (e.g. 87%)                un-instrumented code
          │                                                    ▼
          └──────────────── design additional tests for structural elements not yet reached
```

---

## 6. Experience-based Test Techniques

The three (3) experience-based test techniques we will cover in detail are:

1. Error guessing
2. Exploratory testing
3. Checklist-based testing

### 6.1 Error Guessing Technique

- **Error guessing is**
  - A test technique in which tests are derived on the basis of the tester’s knowledge of past failures, or general knowledge of failure modes.
- Error guessing is a technique that is good to be used as a complement to other more formal techniques. The success of error guessing is very much dependent on the skill of the tester, as good testers know where the defects are most likely to lurk.
- Some people seem to be naturally good at testing. Others are good testers because they have a lot of experience either as a tester or working with a particular system and so are able to pin-point its weaknesses.
  - This is why error guessing, used after more formal techniques have been applied to some extent, can be very effective.
- There are no rules for error guessing. The tester is encouraged to think of situations in which the software may not be able to cope. If anyone ever says of a system or the environment in which it is to operate ‘That could never happen’, it might be a good idea to test that condition, as such assumptions about what will and will not happen in the live environment are often the cause of failures.
- Error guessing may be based on:
  - How the application has worked in the past.
  - What types of mistakes the developers tend to make.
  - Failures that have occurred in other applications.

### 6.2 Exploratory Testing

- **Exploratory testing is**
  - An approach to testing whereby the testers dynamically design and execute tests based on their knowledge, exploration of the test item and the results of previous tests.
- Exploratory testing is a hands-on approach in which testers are involved in minimum planning and maximum test execution. The planning involves the creation of a test charter, a short declaration of the scope of a short time-boxed test effort, the objectives and possible approaches to be used.
- The test design and test execution activities are performed in parallel, typically without formally documenting the test conditions, test cases or test scripts. The tests are informal, because they are not pre-defined or documented in advance in detail.
- As its name implies, exploratory testing is about exploring, finding out about the software, what it does, what it does not do, what works and what does not work. The tester is constantly making decisions about what to test next and where to spend the (limited) time.
- This is an approach that is most useful when there are no or poor specifications and when time is severely limited.
- It can also serve to complement other, more formal testing, helping to establish greater confidence in the software. In this way, exploratory testing can be used as a check on the formal test process by helping to ensure that the most serious defects have been found.

### 6.3 Checklist-based Testing

- **Checklist-based testing is**
  - An experience-based test technique whereby the experienced tester uses a high-level list of items to be noted, checked, or remembered, or a set of rules or criteria against which a product has to be verified.
- Checklist-based testing is testing based on experience, but that experience has been summarized and documented in a checklist. Testers use the checklist to design, implement and execute tests based on the items or test conditions found in the checklist.
- The checklist may be based on:
  - experience of the tester
  - knowledge, for example what is important for the user
  - understanding of why and how software fails.

| | Error guessing | Exploratory testing | Checklist-based testing |
|---|---|---|---|
| Based on | Knowledge of past failures, general knowledge of failure modes | Knowledge, exploration of the test item, results of previous tests | Experience summarized and documented in a checklist |
| Planning | No rules | Minimal: a test charter for a short time-boxed effort | The checklist itself |
| Best used | As a complement, after more formal techniques | When specifications are missing or poor and time is severely limited; as a check on formal testing | To design, implement and execute tests from checklist items |
