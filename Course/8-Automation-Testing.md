# Testing and System Implementation — Session 8: Automation Testing Techniques

> **About this source:** These are the Session 8 lecture slides, with the slide text kept word for word. Title, outline, divider and closing slides were removed. A duplicated slide (Linear Framework) and a repeated sentence were each kept once. The web figures became lists, tables and ASCII diagrams; one decorative image was dropped. 

**Learning outcome:** LO-3: Apply the testing design plan and tools to the testing process.

**References:**
- Dorothy Graham, Rex Black, Erik van Veenendaal. (2019). *Foundations of Software Testing: ISTQB Certification*, 4th Edition. Cengage Learning. Hampshire, UK. ISBN: 9781473764798.
- Black, Rex. (2009). *Managing the testing process: practical tools and techniques for managing hardware and software testing*. 03. Wiley. Indianapolis. ISBN: 9780470404157.
- Dustin, E. (2002). *Automated Software Testing: Introduction, Management, and Performance*. Addison-Wesley Professional.
- Soman, G. J. (2010). *Software Testing Automation Tips*. McGraw-Hill Education.
- Black, R. (2009). *Data-Driven Testing Techniques*. Wiley Publishing.
- Desikan, S., & Ramesh, G. (2007). *Software Testing Principles and Practices*. Pearson Education.
- International Software Testing Qualifications Board (ISTQB). (n.d.). *ISTQB Foundation Level Syllabus*. Retrieved from https://www.istqb.org

**Outline:** Introduction to Automation Testing · Test Automation Frameworks · Test Automation Techniques · Best Practices in Automation Testing · Which Test to Automate · Summary

---

## 1. Introduction to Automation Testing

### 1.1 Definition and Benefits

- Automation testing plays a crucial role in modern software development. It involves using specialized tools and frameworks to execute test cases automatically. This reduces manual effort, ensures consistent results, and accelerates the testing process.
- By automating repetitive tasks, testers can focus on more complex scenarios, enabling faster releases and improved software quality. The process minimizes human error and supports large-scale testing with minimal resource demands.
- **Benefits of Automation Testing:**
  - **Speed:** Faster execution compared to manual testing.
  - **Accuracy:** Reduces human errors.
  - **Reusability:** Test scripts can be reused across multiple projects.
  - **Scalability:** Handles large test suites efficiently.
  - **Coverage:** Increases test coverage by running more test cases simultaneously.

### 1.2 Manual testing vs automated testing

**Figure: Manual Testing vs Automated Testing** (Source: https://www.geeksforgeeks.org/)

| Manual Testing | Automated Testing |
|---|---|
| Human-executed | Script-driven |
| Flexible & intuitive | Fast & repeatable |
| Good for exploratory testing | Ideal for regression testing |
| Time-consuming | High initial setup time |
| Prone to human error | Requires programming skills |
| Best for usability & UI testing | Best for performance & load testing |

**Comparison by parameter** (Source: https://www.geeksforgeeks.org/)

| Parameters | Manual Testing | Automated Testing |
|---|---|---|
| Reliability | Manual testing is not accurate at all times due to human error, thus it is less reliable. | Since it is performed by third-party tools and/or scripts, therefore it is more reliable. |
| Investment | Heavy investment in human resources. | Investment in tools rather than human resources. |
| Time efficiency | Manual testing is time-consuming due to human intervention where test cases are generated manually. | Automation testing is time-saving as due to the use of the tools the execution is faster in comparison to manual testing. |
| Programming knowledge | There is no need to have programming knowledge to write the test cases. | It is important to have programming knowledge to write test cases. |
| Regression testing | There is a possibility that the test cases executed the first time will not be able to catch the regression bugs due to the frequently changing requirements. | When there are changes in the code, regression testing is done to catch the bugs due to changes in the code. |

---

## 2. Test Automation Frameworks

### 2.1 Overview

- Automation frameworks offer a methodical way to create and oversee test scripts. They aid in standardizing testing procedures, enhancing test upkeep, and promoting integration with development processes. The choice of an appropriate framework is influenced by the size, complexity, and specific testing needs of the project.
- Test automation frameworks are essential to any automated testing initiative. They create a uniform testing environment by specifying how test cases should be drafted, run, and maintained. They provide scalability, lessen redundancy, and foster improved collaboration among teams.

### 2.2 Linear Framework

- A linear framework follows a straightforward, script-driven approach where test steps are executed sequentially, similar to a recorded test playback.
  - **When to Use:** Best for small projects or quick functional checks.
  - **Advantages:** Easy to implement and requires minimal setup.
  - **Limitations:** Lacks flexibility and scalability for large projects.
- **Why This Framework Matters:** Linear frameworks work well for small, one-off projects or proof-of-concept testing. They are especially useful when minimal technical setup is required.
- **Additional Details:** This framework is ideal for small, time-sensitive projects where repetitive tasks need quick validation without complex structures.

### 2.3 Modular Framework

- The modular framework divides the application under test into smaller, manageable modules. Each module has its independent tests that can be combined for larger test scenarios.
  - **When to Use:** Suitable for medium to large projects.
  - **Advantages:** Improves code reusability and simplifies maintenance.
  - **Limitations:** Requires more complex setup and management.
- **Why This Framework Matters:** Modular frameworks promote better organization and reduce test maintenance costs by allowing test cases to be created and updated independently.
- **Additional Details:** This approach supports scalability, making it easier to update specific modules without affecting the entire framework.

### 2.4 Data-Driven Framework

- A data-driven framework separates test scripts from test data, allowing input values to be stored in external files such as Excel or CSV.
  - **When to Use:** Useful for applications requiring varied test inputs.
  - **Advantages:** Enhances scalability and reduces test case duplication.
  - **Limitations:** Requires careful management of test data.
- **Why This Framework Matters:** Data-driven frameworks are essential for applications requiring extensive test coverage with multiple input scenarios. They enable efficient handling of large test datasets.
- **Additional Details:** This framework is perfect for scenarios requiring extensive input combinations, such as form validations and login functionalities.

### 2.5 Keyword-Driven Framework

- This framework uses predefined keywords representing specific actions. Testers define tests by combining these keywords in test scripts.
  - **When to Use:** Ideal for teams with limited programming skills.
  - **Advantages:** Simplifies test creation and supports non-technical users.
  - **Limitations:** Requires an extensive initial setup.
- **Why This Framework Matters:** Keyword-driven frameworks lower the technical barrier for non-programmers and foster better collaboration between business and technical teams.
- **Additional Details:** Suitable for cross-functional teams where business analysts and testers collaborate without writing complex code.

### 2.6 Hybrid Framework

- The hybrid framework combines multiple frameworks like Data-Driven and Keyword-Driven approaches to leverage their strengths.
  - **When to Use:** Ideal for complex enterprise-level projects.
  - **Advantages:** Customizable and scalable for various project needs.
  - **Limitations:** Involves high initial setup and maintenance costs.
- **Why This Framework Matters:** Hybrid frameworks are highly customizable and adaptable. They are ideal for enterprise-level projects requiring flexibility and comprehensive testing coverage.
- **Additional Details:** This approach is commonly used in large organizations where testing requirements evolve frequently.

### 2.7 The five frameworks side by side

| Framework | How it works | When to use | Advantages | Limitations |
|---|---|---|---|---|
| Linear | Test steps executed sequentially, like a recorded playback | Small projects, quick functional checks | Easy to implement, minimal setup | Lacks flexibility and scalability for large projects |
| Modular | Application split into modules, each with independent tests that can be combined | Medium to large projects | Code reusability, simpler maintenance | More complex setup and management |
| Data-driven | Test scripts separated from test data (Excel, CSV) | Applications needing varied test inputs | Scalability, less test case duplication | Careful test data management needed |
| Keyword-driven | Tests built by combining predefined action keywords | Teams with limited programming skills | Simpler test creation, supports non-technical users | Extensive initial setup |
| Hybrid | Combines frameworks, e.g. data-driven + keyword-driven | Complex enterprise-level projects | Customizable, scalable | High initial setup and maintenance costs |

---

## 3. Test Automation Techniques

### 3.1 Test case prioritization

- Test case prioritization involves selecting and ranking test cases based on their criticality and business impact. The primary goal is to automate the most important and frequently used features first, ensuring that high-value functionalities are tested early and often.
- **Why It Matters:**
  - Helps manage limited testing resources efficiently.
  - Reduces risk by addressing the most vulnerable areas of the application.
- **Example:** Automating login, payment processing, or other critical features of an e-commerce platform.

**Figure: Test Case Prioritization** (Source: https://www.browserstack.com). Five test cases are each given a priority from P1 (highest) to P4, then ordered so the highest-priority test runs first. A side panel shows the test case fields a tool records, such as State, Priority (e.g. Critical), Type of Test Case, Automation Status, Owner and Jira Issues.

```text
  TEST CASE    PRIORITY                 EXECUTION ORDER
  TC 1         P3                       1st  TC 3  (P1)
  TC 2         P2          ──────►      2nd  TC 2  (P2)
  TC 3         P1  (highest)            3rd  TC 1  (P3)
  TC 4         P3                       ...
  TC 5         P4  (lowest)             last TC 5  (P4)
```

### 3.2 Data-driven testing

- Data-driven testing allows tests to run with different sets of input data by separating test logic from test data. Input values are stored externally in files such as Excel, CSV, or databases.
- **Why It Matters:**
  - Enhances reusability by enabling the same test scripts to run with multiple datasets.
  - Reduces the need to create multiple test cases for similar functionalities.
- **Example:** Testing a login feature with valid and invalid credentials using a spreadsheet.

**Figure: Data-driven testing flow** (Source: https://www.browserstack.com)

```text
  ┌───────────┐  test data   ┌─────────────┐          ┌─────────────────────────┐
  │ TEST DATA │ ───────────► │ TEST SCRIPT │ ───────► │ APPLICATION UNDER TEST  │
  │ (Excel,   │              └─────────────┘          └────────────┬────────────┘
  │ CSV, DB)  │                                                    │
  └─────┬─────┘                                                    │ actual output
        │ expected output     ┌─────────────────────────┐          │
        └───────────────────► │ TEST SCRIPT compares     │ ◄────────┘
                              │ expected vs actual       │
                              └─────────────────────────┘
```

### 3.3 Behaviour-driven development

- Behaviour-Driven Development (BDD) involves writing test scenarios in plain, understandable language using a specific format such as Given-When-Then. Tools like Cucumber, SpecFlow, and Behave facilitate this process by enabling seamless communication between technical and non-technical stakeholders.
- **Why It Matters:**
  - Encourages collaboration between developers, testers, and business analysts.
  - Makes test cases easier to understand and maintain.
- **Example:** Writing a test case for a login feature: "Given a registered user, when they enter valid credentials, then they should see their dashboard."

```gherkin
Scenario: Login with valid credentials
  Given a registered user
  When they enter valid credentials
  Then they should see their dashboard
```

**Figure: The BDD cycle** (Source: https://www.browserstack.com)

```text
  Most valuable item on the backlog
                │
                ▼
  ┌──► 1. ILLUSTRATE ── BA, testers, developers and business agree on
  │       business rules, examples and a shared understanding
  │                │
  │                ▼
  │    2. FORMULATE ── executable specifications, wireframes…
  │                │
  │                ▼
  │    3. AUTOMATE ── automated acceptance tests, living documentation
  │                │
  │                ▼
  │    4. VALIDATE ── feedback, visibility, valuable software
  │                │
  │                ▼
  └─── 5. DEMONSTRATE
```

### 3.4 Continuous testing

- Continuous testing involves integrating automated testing into Continuous Integration/Continuous Deployment (CI/CD) pipelines. This ensures that every code change is validated through automated tests before being deployed.
- **Why It Matters:**
  - Detects and resolves bugs early in the development cycle.
  - Enhances software quality by maintaining consistent testing.
- **Example:** Using Jenkins or CircleCI to run unit, integration, and end-to-end tests automatically after every code commit.

```text
  code commit ──► CI/CD pipeline (e.g. Jenkins, CircleCI) ──► unit tests ──► integration tests ──► end-to-end tests ──► deploy
                                                                  └──────────── any failure stops the change ────────────┘
```

---

## 4. Best Practices in Automation Testing

### 4.1 Overview

- Automation testing success depends on following industry best practices that ensure efficiency, maintainability, and scalability. Adopting these practices helps testing teams achieve consistent results, reduce manual intervention, and ensure long-term project success.
- An effective automation strategy involves selecting appropriate test cases, maintaining well-structured test scripts, conducting regular reviews, and using relevant tools aligned with project requirements. Following these principles minimizes technical debt and maximizes project ROI.
- Each best practice contributes to a robust testing framework, helping teams deliver high-quality software.
- There are four (4) best practices that we could do in this automation testing:
  1. Select Test Cases Wisely
  2. Ensure Maintainability
  3. Conduct Code Reviews
  4. Use Relevant Tools

*(The deck has no detail slide for "Conduct Code Reviews"; the other three are below.)*

### 4.2 Select test cases wisely

- Not all test cases are suitable for automation. The most effective approach is to focus on automating repetitive, time-consuming, and high-impact test cases that provide maximum business value.
- **Why It Matters:**
  - Saves time by automating frequently used tests.
  - Reduces manual testing effort, freeing testers for complex tasks.
- **Example:**
  - Automate login,
  - search, and
  - checkout processes in an e-commerce system where consistent testing is crucial.

*(Decorative illustration omitted: a "Select Test Cases Wisely" poster listing login, search and high-priority test cases.)*

### 4.3 Ensure Maintainability

- Automation scripts must be well-organized, modular, and maintainable. Writing modular test scripts reduces the time required for updates when the application changes. Reusable components improve overall efficiency.
- **Why It Matters:**
  - Simplifies updates when application features change.
  - Reduces technical debt and boosts long-term productivity.
- **Example:** Create separate modules for login, search, and payment that can be reused across different tests and projects.

### 4.4 Use Relevant Tools

- Selecting the right automation tools based on the project’s technology stack ensures compatibility, better performance, and a smoother testing process. Tools should align with testing requirements such as UI, API, or mobile app testing.
- **Why It Matters:**
  - Maximizes automation capabilities by leveraging specialized tools.
  - Reduces integration challenges and improves project workflow.
- **Example:** Use Selenium for web testing, Appium for mobile testing, and Postman for API testing.

**Figure: Front-End Automation Testing Tools** (Source: https://www.geeksforgeeks.org/)

1. Cypress
2. Selenium
3. TestComplete
4. Playwright
5. WebdriverIO
6. Jest
7. Katalon Studio
8. Appium
9. LambdaTest
10. TestPlant

---

## 5. Which Test to Automate?

Below are some of the parameters to decide which tests to automate:

- **Repetitive tests:** Tests that are consistent and can be replicated should be automated for future use.
- **Tests needing multiple data inputs:** Comprehensive tests that utilize various data sets are suitable for automation.
- **Critical business tests:** Important high-risk test cases essential to business operations can be automated and set to run on a regular basis.
- **Deterministic tests:** Tests where it’s clear for the computer to determine a pass or fail can be automated.
- **Laborious tests:** Test cases that require performing the same action multiple times can be automated so that computers handle the repetitive tasks, as humans often struggle with these tasks efficiently, leading to a higher risk of mistakes.

---

## 6. Summary: Why Use Automation Testing in Future Testing Processes?

- Automation testing plays a critical role in modern software development. By reducing manual tasks, automation testing ensures consistent and efficient test execution, helping teams meet tight deadlines while maintaining high-quality standards. As applications grow in complexity, manual testing alone becomes insufficient. Automation testing allows repetitive tasks to be performed faster, giving testers more time to focus on complex scenarios.
- Automation testing enables faster software releases, better product reliability, and lower development costs. It empowers development teams to catch defects early, ensuring that businesses stay competitive and responsive to customer demands. Automation isn't just a trend—it's a necessity for future-proofing any software development process.
