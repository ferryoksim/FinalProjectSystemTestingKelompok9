# Testing and System Implementation — Session 4: Static Test Techniques

> **About this source:** These are the Session 4 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed, and the SmartArt diagrams became lists and ASCII diagrams. The slides' own tables are kept as tables. 

**Learning outcome:** LO-2: Explain the test process and types for a software project.
**References:** Graham, Black & van Veenendaal (2019), *Foundations of Software Testing: ISTQB Certification*, 4th ed., Cengage (ISBN 9781473764798); Black (2009), *Managing the Testing Process*, 3rd ed., Wiley (ISBN 9780470404157).
**Sub-topics:** Static techniques and test process · Benefits of static testing · Work product review process · Roles and responsibilities in a formal review · Applying review techniques · Success factors for reviews

---

## 1. Static Test Techniques in Overview

- Static test techniques provide a powerful way to improve the quality and productivity of software development.
- This chapter describes static test techniques, including reviews, and provides an overview of how they are conducted.
- The fundamental objective of static testing is to improve the quality of software work products by assisting engineers to recognize and fix their own defects early in the software development process.
- While static testing techniques will not solve all the problems, they are enormously effective.
- Static techniques can improve both quality and productivity by impressive factors.

- In the previous session, we saw that testing is defined as all life cycle activities, both static and dynamic, to do with planning, preparing and evaluating software and related work products.
- **Static testing is**
  - Testing a work product without code being executed.
- **Dynamic testing is**
  - Testing that involves the execution of the software of a component or system.
- The difference between those two above: considering the code we want to evaluate; dynamic testing actually executes that code; static testing (including static analysis) does NOT execute the code we are evaluating.

---

## 2. Static & Dynamic Testing

### 2.1 Work Products That Can Be Examined by Static Testing

- Static analysis is most often used to evaluate code against various criteria, such as adherence to coding standards, thresholds for complexity, spelling and grammar correctness and reading difficulty.
- However, static testing is broader than automated evaluations; reviews can be applied to any type of work product, including:
  1. Any type of specification: business requirements, functional requirements, security requirements.
  2. Epics, user stories and acceptance criteria.
  3. Code
  4. Testware
  5. User guides
  6. Models such as activity diagrams

### 2.2 Benefits of Static Testing

- The use of static testing, such as reviews on software work products, has two major advantages:
  - Since static testing can start early in the life cycle, early feedback on quality issues can be established.
    - For example an early validation of user requirements rather than late in the life cycle during acceptance testing. Feedback during design review or backlog refinement is more useful than after a feature has been built.
  - By detecting defects at an early stage, rework costs are most often relatively low, and thus relatively cheap improvements to the quality of software products can be achieved, as many of the follow-on costs of late updates are avoided.
    - For example additional regression tests, confirmation tests, etc.

### 2.3 Static Testing vs Dynamic Testing

| Aspect | Static Testing | Dynamic Testing |
|---|---|---|
| Objective | To assess quality and identify defects early. | To assess quality and identify defects. |
| Execution | Software is not executed. | Software is executed with input values. |
| Defects Identified | Finds defects in documentation, code structure, or logic without running the program. | Finds defects during the execution of code, like runtime errors or unexpected outputs. |
| Method | Involves manual reviews or using tools (e.g., static analysis tools). | Involves running the software and verifying its behavior/output against expectations. |
| Timing | Used early in the development process. | Used later after the code is ready to run. |
| Examples | Code reviews, walkthroughs, inspections. | Unit tests, integration tests, system tests. |
| Nature | Preventive (focuses on identifying issues before execution). | Corrective (focuses on identifying issues during execution). |

- Compared to dynamic testing, static testing finds defects rather than failures.
- In the early chapter we made a distinction between errors, defects and failures.
  - An error is a mistake made by a human being (for example in writing code),
  - A defect is something that is wrong (for example in the code itself) and
  - A failure is when the system or component does not perform as it should (for example returns the wrong balance).
- Static testing does not cause the system or component to do anything, so it cannot find failures; only dynamic testing can do that.

```text
  ERROR (human mistake) ──► DEFECT (something wrong in the work product) ──► FAILURE (system misbehaves when run)
                            ▲                                                ▲
                            static testing finds these                       only dynamic testing finds these
```

---

## 3. Review Process

### 3.1 Overview

- In this section, we will focus on reviews as a distinct – and distinctly useful – form of static testing.
- We’ll discuss the process for carrying out reviews. We’ll talk about who does what in a review meeting and as part of the review process.
- We’ll cover types of reviews that you can use. We’ll look at different variations for reviews based on different ways to prepare for and perform reviews, and finally we will look at success factors to enable the most effective and efficient reviews possible.
- One reason why reviews are so useful is that having a different person look at a work product is a way to overcome cognitive bias, the tendency to see what we intended rather than what we actually wrote.

### 3.2 Review is?

- **Review is**
  - A type of static testing during which a work product or process is evaluated by one or more individuals to detect issues and to provide improvements.
- Reviews vary from very informal to formal (that is, well-structured and regulated).
- Although inspection is perhaps the most documented and formal review technique, it is certainly not the only one.
- The formality of a review process is related to factors such as the maturity of the development process, any legal or regulatory requirements or the need for an audit trail.

### 3.3 Informal Review vs Formal Review

| Aspect | Informal Review | Formal Review |
|---|---|---|
| Definition | A review that does not follow a formal or documented procedure. | A review that follows a defined process with a formally documented output. |
| Documentation | Not required. | Requires documented results and outputs. |
| Process | Flexible, no specified structure. | Follows specified procedures and steps. |
| Team Participation | Often performed casually, may not involve a team. | Involves team participation during the review. |
| Application | Applied early in the product life cycle. | Typically applied in a structured environment at defined stages. |
| Commonality | The most common type of review. | More formal and rigorous, less frequent. |
| Focus | Quick checks for issues or improvements. | Detailed, thorough evaluation with recorded outcomes. |

---

## 4. Work Product Review Process

### 4.0 Review Process Activities

- In contrast to informal reviews, formal reviews follow a formal process. Informal reviews may perform at least some of the same activities to some extent.
- The review process consists of the following main activities:

```text
  1. Planning ──► 2. Initiate Review ──► 3. Individual Review ──► 4. Issue Communication & Analysis ──► 5. Fixing & Reporting
```

### 4.1 Planning

The Foundation Syllabus specifies the following elements of the planning activity:

1. Defining the scope of the review: the purpose of the review.
2. Estimating effort and the timeframe for the review.
3. Identifying review characteristics such as the type of review with roles, activities and checklists.
4. Selecting the people to participate in the review and allocating roles to each reviewer.
5. Defining the entry and exit criteria for more formal review types.
6. Checking that entry criteria are met before the review starts.

- For more formal reviews, for example inspections, the facilitator performs an entry check and defines at this stage formal exit criteria.
- The entry check is carried out to ensure that the reviewers’ time is not wasted on a work product that is not ready for review. A work product containing too many obvious mistakes is clearly not ready to enter a formal review process, and it could even be very harmful to the review process.
- If the work product passes the entry check, the review leader and author decide which part(s) of it to review. Because the human mind can comprehend a limited set of pages at one time, the number should not be too high.
  - The team normally consists of four to six participants, including facilitator (moderator) and author. To improve the effectiveness of the review, different roles may be assigned to each of the participants.

### 4.2 Initiate Review

The Foundation Syllabus specifies the following activities for initiating a review:

1. Distributing the work products and any other relevant material such as logging forms, checklist, etc.
2. Explaining the scope, objectives, process, roles and work products to the participants.
3. Answering any questions that participants may have about the review.

- The goal of this set of activities is to get everybody on the same wavelength regarding the work product under review and to commit to the time that will be spent on checking (that is, individual reviewing).
- The result of the entry check and defined exit criteria are discussed in case of a more formal review. This stage of the review process is important to increase the motivation of reviewers and thus the effectiveness of the review process.
- The review initiation may be done remotely, or it may involve a meeting (in person or using video conferencing). If a meeting is held, the reviewers receive a short introduction to the objectives of the review and the work products.

### 4.3 Individual Review

The Foundation Syllabus specifies the following activities for the individual review:

1. Reviewing all or part of the work document(s).
2. Noting potential defects, recommendations and questions.

- In the individual review, the participants work alone on the work product under review using the related work products, procedures, rules and checklists provided. The individual participants identify defects, recommendations, questions and comments, according to their understanding of the work product and the particular role they have been given.
- All issues are recorded, preferably using a logging form. Spelling mistakes are recorded on the work product under review, but not mentioned during the meeting.
- A critical success factor for a thorough preparation is the number of pages individually reviewed per hour. This is called the checking rate. The optimum checking rate is the result of a mix of factors, including the type of work product, its complexity, the number of related work products and the experience of the reviewer.

### 4.4 Issue Communication & Analysis

The Foundation Syllabus specifies the following activities for issue communication and analysis:

1. Communicating identified potential defects, for example in a review meeting.
2. Analyzing potential defects, assigning ownership and status to them.
3. Evaluating and documenting quality characteristics.
4. Evaluating the review findings against the exit criteria to make a review decision.

- In a formal review, the things found by the individual reviewers are communicated to the author of the work product (or the person who will fix defects), and may also be communicated to the other reviewers.
- We may refer to these as issues at this point because we do not yet know if they are defects or not. The issues may be communicated electronically, or in a review meeting, which may consist of the following activities (partly depending on the review type):
  - Logging,
  - Discussion,
  - Decision making.

```text
  REVIEW MEETING (formal review)
  LOGGING ──► DISCUSSION ──► DECISION MAKING
  (no real    (discussion     (decision on the work product,
   discussion; items handled)   sometimes based on formal
   scribe logs)                 exit criteria)
```

#### 4.4.1 Logging in a Review Meeting

- A separate person to do the logging (a scribe) is especially useful for formal review types such as an inspection.
  - To ensure progress and efficiency, no real discussion is allowed during logging. If an issue needs discussion, the item is noted as a discussion item and then handled in the discussion part of the meeting.
  - A detailed discussion on whether or not an issue is a defect is not very meaningful, as it is much more efficient to simply log it and proceed to the next one.
- The participant who identifies the defect may propose the severity, or the facilitator may assign a severity. If reviewers assign severity, it is important that the meaning of each category is understood by all reviewers in the same way.

#### 4.4.2 Severity

Severity classes could be:

| Severity | Meaning |
|---|---|
| Critical | Defects will cause downstream damage; the scope and impact of the defect is beyond the work product under inspection. |
| Major | Defects could cause a downstream effect, for example a fault in a design can result in an error in the implementation. |
| Minor | Defects are not likely to cause downstream damage, for example non-compliance with the standards and templates. |

#### 4.4.3 Discussion Part of a Review Meeting

- For a more formal review, the issues classified as discussion items will be handled during a discussion part of the review meeting, which occurs after the logging has been completed. Less formal reviews will often not have separate logging and discussion parts and will start immediately with logging mixed with discussion.
- Participants can take part in the discussion by bringing forward their comments and reasoning.
- The facilitator also paces this part of the meeting and ensures that all discussed items either have an outcome by the end of the meeting or are noted as an action point if the issue cannot be solved during the meeting.
- The outcome of discussions is documented for future reference.

#### 4.4.4 Decision-Making Part of a Review Meeting

- At the end of the meeting, a decision on the work product under review has to be made by the participants, sometimes based on formal exit criteria.
- The most important exit criterion may be the average number of critical and/or major defects found per page.
  - If the number of defects found per page exceeds a certain level, the work product may need to be reviewed again, after it has been reworked. If the work product complies with the exit criteria, it will be checked later by the review leader, facilitator or one or more participants.
  - Subsequently, the work product can leave the review process.

### 4.5 Fixing and Reporting

The Foundation Syllabus specifies the following activities for fixing and reporting:

1. Creating defect reports for those findings that require changes.
2. Fixing defects found (typically done by the author) in the work product reviewed.
3. Communicating defects to the appropriate person or team.
4. Recording updated status of defects.
5. Gathering metrics (for more formal review types), for example of defects fixed, deferred, etc.
6. Checking that exit criteria are met.
7. Accepting the work product when the exit criteria are reached.

- Defect reports may have been recorded in a general defect logging tool (for example also used by testers) or may have been recorded in a review log.

---

## 5. Roles and Responsibilities in a Formal Review

- The participants in any type of formal review should have adequate knowledge of the review process.
- In the case of an inspection or technical review, participants should have been properly trained, as both types of review have proven to be far less successful without trained participants. This indeed is a critical success factor.
- The best formal reviews come from well-organized teams, guided by trained facilitators (moderators).
- Within a review team, six types of roles can be distinguished:
  1. author,
  2. management,
  3. facilitator (or moderator),
  4. review leader,
  5. reviewers and
  6. scribe (or recorder).

- **The author** has two main responsibilities:
  - Creating the work product under review.
  - Fixing defects in the work product (if necessary).
- **Management** has five main responsibilities:
  - Ensuring that reviews are planned.
  - Deciding on the execution of reviews.
  - Assigning staff, budget and time.
  - Monitoring ongoing cost effectiveness.
  - Executing control decisions in the event of inadequate outcomes.
- **Facilitator or moderator** has three main responsibilities:
  - Ensuring the effective running of review meetings (when held).
  - Mediating, if necessary, between the various points of view.
  - Being the person upon whom the success of the review often depends.
- **Leader** has two main responsibilities:
  - Taking overall responsibility for the review.
  - Deciding who will be involved.
- **Reviewers** have three main responsibilities:
  - Being subject matter experts, persons working on the project, stakeholders with an interest in the work product, and/or individuals with specific technical or business backgrounds.
  - Identifying potential defects in the work product under review.
  - Representing different perspectives as requested, for example tester, developer, user, operator, business analyst, etc.
- **Scribe or recorder** has two main responsibilities:
  - Collating potential defects found during the individual review activity.
  - Recording new potential defects, open points and decisions from the review meeting (when held).

| Role | Main responsibilities |
|---|---|
| Author | Creates the work product; fixes its defects (if necessary) |
| Management | Ensures reviews are planned; decides on their execution; assigns staff, budget and time; monitors cost effectiveness; executes control decisions if outcomes are inadequate |
| Facilitator (moderator) | Runs review meetings effectively; mediates between points of view; the person the review's success often depends on |
| Review leader | Overall responsibility for the review; decides who will be involved |
| Reviewers | Subject matter experts / project members / stakeholders; identify potential defects; represent different perspectives |
| Scribe (recorder) | Collates potential defects from individual review; records new defects, open points and decisions from the meeting |

---

## 6. Types of Review

### 6.1 Informal Review

An informal review is characterized by the following attributes:

- Main purpose/objective: detecting potential defects.
- Possible additional purposes: generating new ideas or solutions, quickly solving minor problems.
- Not based on a formal (documented) review process.
- May not involve a review meeting.
- May be performed by a colleague of the author (buddy check) or by more people.
- Results may be documented (but often are not).
- Varies in usefulness depending on the reviewer(s).
- Use of checklists is optional.
- Very commonly used in Agile development.

### 6.2 Walkthrough

- **Walkthrough is**
  - A type of review in which an author leads members of the review through a work product and the members ask questions and make comments about possible issues.
- A walkthrough is characterized by the following attributes:
  - Main purposes: find defects, improve the software product, consider alternative implementations, evaluate conformance to standards and specifications.
  - Possible additional purposes: exchanging ideas about techniques or style variations, training of participants, achieving consensus.
  - Individual preparation before the review meeting is optional.
  - Review meeting is typically led by the author of the work product.
  - Use of a scribe is mandatory.
  - Use of checklists is optional.
  - May take the form of scenarios, dry runs or simulations.
  - Potential defect logs and review reports may be produced.
  - May vary in practice from quite informal to very formal.

### 6.3 Technical Review

- **Technical review is**
  - A formal review type by a team of technically-qualified personnel that examines the suitability of a work product for its intended use and identifies discrepancies from specifications and standards.
- A technical review is characterized by the following attributes:
  - Main purposes: gaining consensus, detecting potential defects.
  - Possible further purposes: evaluating quality and building confidence in the work product, generating new ideas, motivating and enabling authors to improve future work products, considering alternative implementations.
  - Reviewers should be technical peers of the author, and technical experts in relevant disciplines.
  - Individual preparation before the review meeting is required.
  - Review meeting is optional, ideally led by a trained facilitator (typically not the author).
  - Scribe is mandatory, ideally not the author.
  - Use of checklists is optional.
  - Potential defect logs and review reports are typically produced.

### 6.4 Inspection

- **Inspection is**
  - A type of formal review to identify issues in a work product, which provides measurement to improve the review process and the software development process.

| Aspect | Details |
|---|---|
| Main Purposes | Detecting defects, evaluating quality, building confidence, preventing future similar issues. |
| Further Purposes | Motivating authors, improving work products, achieving consensus, and enhancing development processes. |
| Process | Follows a defined process with formal outputs using rules and checklists. |
| Roles | Clearly defined roles include: facilitator/moderator, scribe, reader, and reviewers (peers/experts). |
| Preparation | Requires individual preparation before the review meeting. |
| Criteria | Entry and exit criteria must be specified and adhered to. |
| Review Meeting | Led by a trained facilitator/moderator (not the author); author cannot assume key roles like reader, scribe, or leader. |
| Outputs | Produces potential defect logs and review reports. |
| Metrics | Metrics are collected to improve the software development and inspection processes. |

### 6.5 The four review types side by side

| | Informal review | Walkthrough | Technical review | Inspection |
|---|---|---|---|---|
| Main purpose | Detecting potential defects | Find defects, improve the product, consider alternatives, evaluate conformance | Gaining consensus, detecting potential defects | Detecting defects, evaluating quality, building confidence, preventing similar issues |
| Formal process | No | Varies (quite informal to very formal) | Formal | Formal, defined process with rules and checklists |
| Meeting led by | May have no meeting | The author | Trained facilitator (typically not the author); meeting optional | Trained facilitator/moderator (not the author) |
| Individual preparation | — | Optional | Required | Required |
| Scribe | — | Mandatory | Mandatory, ideally not the author | Defined role |
| Checklists | Optional | Optional | Optional | Used (rules and checklists) |
| Outputs | Results may be documented (often not) | Defect logs and review reports may be produced | Defect logs and review reports typically produced | Defect logs, review reports and metrics |

```text
  LEAST FORMAL ─────────────────────────────────────────────────────► MOST FORMAL
  Informal review ──► Walkthrough ──► Technical review ──► Inspection
```

---

## 7. Success Factors for Reviews

### 7.1 Organizational success factors for reviews

1. Have clear objectives
2. Pick the right review type and technique
3. Review materials need to be kept up to date
4. Limit the scope of the review
5. It takes time

### 7.2 People-related success factors for reviews

- Limit the scope of the review and pick things that really count
- Defects found should be welcomed
- Review meetings are well managed
- Trust is critical
- How you communicate is important
- Follow the rules but keep it simple
- Train participants
- Continuously improve process and tools
- Just do it!
