# Testing and System Implementation — Session 2: Software Development Life Cycle Models

> **About this source**
> - **What it is:** The lecture slides for Session 2 (*Software Development Life Cycles*) of of Testing and System Implementation course, adapted into a readable document. The slide text is kept word for word.
> - **What was changed:** The title, sub-topics, section-divider and closing slides were removed. Slides marked "(cont..)" were merged into their sections. The six SmartArt diagrams were recovered as numbered lists: characteristics of good testing, the four test levels, the RUP phases, the Spiral steps, the Agile Manifesto values, and the factors for choosing a model. Figure 2.1 (Waterfall), Figure 2.2 (V-model), Figure 2.3 (Iterative development) and the incremental vs. iterative painting frames were redrawn as ASCII diagrams. Stage names use industry terms: Architecture design, Module design, Development / Coding and Unit testing. The slides say Global design, Detailed design, Implementation and Component testing. One note was added in Section 4.

**Learning outcomes:**
- LO-1: Explain the fundamentals of testing
- LO-2: Explain the test process and types for a software project

**References:**
- Dorothy Graham, Rex Black, Erik van Veenendaal. (2019). *Foundations of Software Testing: ISTQB Certification*, 4th Edition. Cengage Learning. Hampshire, UK. ISBN: 9781473764798.
- Black, Rex. (2009). *Managing the testing process: practical tools and techniques for managing hardware and software testing*. 03. Wiley. Indianapolis. ISBN: 9780470404157.

**Sub-topics:** Definition of software development life cycles · Sequential development models · Iterative and incremental development models · Testing in iterative and incremental development models · Agile Development Models

---

## 1. Development Process in Testing

### 1.1 Overview

- The SDLC process adopted for a project will depend on the project aims and goals. There are numerous development life cycles that have been developed to achieve different required objectives.
- These life cycles range from lightweight and fast methodologies, where time to market is of the essence, through to fully controlled and documented methodologies.
- Each of these methodologies has its place in modern software development, and the most appropriate development process should be applied to each project. The models specify the various stages of the process and the order in which they are carried out.

- Testing does not exist in isolation; test activities are highly related to software development activities.
- It will define the what, where and when of our planned testing, influence regression testing and largely determine which test techniques to use.
- The way testing is organized must fit the development life cycle or it will fail to deliver its benefit. If time to market is the key driver, then the testing must be fast and efficient.
- If a fully documented software development life cycle, with an audit trail of evidence, is required, the testing must be fully documented.

### 1.2 Characteristics of Good Testing

Whichever life cycle model is being used, there are several characteristics of good testing:

1. For every development activity there is a corresponding test activity.
2. Each test level has test objectives specific to that level.
3. The analysis and design of tests for a given test level should begin during the corresponding software development activity.
4. Testers should participate in discussions to help define and refine requirements and design.

---

## 2. Sequential Development Models

- **Sequential development model is**
  - A type of development life cycle model in which a complete system is developed in a linear way of several discrete and successive phases with no overlap between them.
- A sequential development model is one where the development activities happen in a prescribed sequence.
- The models assume a linear sequential flow of activities; the next phase is only supposed to start when the previous phase is complete.
- But practice does not conform to theory:
  - The activities will overlap, and things will be discovered in a later phase that may invalidate assumptions made in previous phases (which were supposed to be finished), i.e.:
    - Waterfall Model
    - V-Model

### 2.1 Waterfall Model

**Figure 2.1 — Waterfall model.** A staircase of boxes flowing downward. It starts from a cloud labelled "need, wish, policy, law" and ends with Testing.

```text
   ( need, wish, )
   ( policy, law )
         │
         ▼
   ┌──────────────┐
   │     User     │
   │ requirements │
   └──────┬───────┘
          ▼
      ┌──────────────┐
      │    System    │
      │ requirements │
      └──────┬───────┘
             ▼
         ┌──────────────┐
         │ Architecture │
         │    design    │
         └──────┬───────┘
                ▼
            ┌──────────┐
            │  Module  │
            │  design  │
            └────┬─────┘
                 ▼
             ┌──────────────────────┐
             │ Development / Coding │
             └──────────┬───────────┘
                        ▼
                    ┌─────────┐
                    │ Testing │
                    └─────────┘
```

*Source: Graham (2019)*

- The waterfall model (in Figure 2.1) was one of the earliest models to be designed. It has a natural timeline where tasks are executed in a sequential fashion. We start at the top of the waterfall with a feasibility study and flow down through the various project tasks, finishing with implementation into the live environment.
- With all waterfall models, however, testing tends to happen towards the end of the life cycle, so defects are detected close to the live implementation date.
- With this model, it is difficult to get feedback passed backwards up the waterfall and there are difficulties if we need to carry out numerous iterations for a particular phase.

### 2.2 V-Model

- The V-model was developed to address some of the problems experienced using the traditional waterfall approach.
- Defects were being found too late in the life cycle, as testing was not involved until the end of the project. Testing also added lead time due to its late involvement.
- The V-model provides guidance on how testing begins as early as possible in the life cycle. It also shows that testing is not only an execution-based activity.
- There are a variety of activities that need to be performed before the end of the coding phase. These activities should be carried out in parallel with development activities, and testers need to work with developers and business analysts so they can perform these activities and tasks, producing a set of test deliverables.

**Figure 2.2 — V-model.** The development activities run down the left arm, Development / Coding sits at the bottom point, and the test execution levels run up the right arm to the operational system. Each left-arm activity is linked across to its matching test level. The top three links are labelled with where that test is prepared.

```text
 ( need, wish, )                                              ┌─────────────┐
 ( policy, law )                                              │ Operational │
        │                                                     │   system    │
        ▼                                                     └──────▲──────┘
 ┌──────────────┐        Preparation                        ┌────────┴───────┐
 │ User         │ ─────► Acceptance test ─────────────────► │ Acceptance     │
 │ requirements │                                           │ test execution │
 └──────┬───────┘                                           └────────▲───────┘
   ┌────▼─────────┐      Preparation                      ┌──────────┴─────┐
   │ System       │ ───► System test ───────────────────► │ System         │
   │ requirements │                                       │ test execution │
   └────┬─────────┘                                       └──────────▲─────┘
     ┌──▼───────────┐    Preparation                    ┌────────────┴───┐
     │ Architecture │ ─► Integration test ────────────► │ Integration    │
     │ design       │                                   │ test execution │
     └──┬───────────┘                                   └────────────▲───┘
       ┌▼─────────┐                                   ┌──────────────┴─┐
       │ Module   │ ────────────────────────────────► │ Unit test      │
       │ design   │                                   │ execution      │
       └────┬─────┘                                   └───────▲────────┘
            │          ┌──────────────────────┐               │
            └────────► │ Development / Coding │ ──────────────┘
                       └──────────────────────┘
```

| Left arm (development) | Link | Right arm (test execution) |
|---|---|---|
| User requirements | Preparation: Acceptance test | Acceptance test execution → Operational system |
| System requirements | Preparation: System test | System test execution |
| Architecture design | Preparation: Integration test | Integration test execution |
| Module design | (direct arrow) | Unit test execution |
| Development / Coding (bottom of the V) | | |

*Source: Graham (2019).* *Note: industry terms used; the slides say Global design, Detailed design, Implementation and Component test(ing).*

- The work products produced by the developers and business analysts during development are the basis of testing in one or more levels.
  - By starting test design early, defects are often found in the test basis documents. A good practice is to have testers involved even earlier, during the review of the (draft) test basis documents.
- The V-model is a model that illustrates how testing activities (verification and validation) can be integrated into each phase of the life cycle.
- Within the V-model, validation testing takes place especially during:
  - The early stages, for example reviewing the user requirements
  - Late in the life cycle, for example during user acceptance testing.

#### The four test levels of the V-model

Although variants of the V-model exist, a common type of V-model uses four test levels. (In the next session we will see more on test levels.) The four test levels used, each with their own objectives, are:

1. **Unit testing:** searches for defects in and verifies the functioning of software components.
2. **Integration testing:** tests interfaces between components, interactions to different parts of a system.
3. **System testing:** concerned with the behaviour of the whole system/product as defined by the scope of a development project or product.
4. **Acceptance testing:** validation testing with respect to user needs, requirements and business processes conducted to determine whether to accept the system.

---

## 3. Iterative & Incremental Development Models

- Not all life cycles are sequential. There are also iterative and incremental life cycles where, instead of one large development timeline from beginning to end, we cycle through several smaller self-contained life cycle phases for the same project.
- As with the V-model, there are many variants of iterative and incremental life cycles.
- To better understand the meaning of these two terms, consider the following two sequences of producing a painting.
  - **Incremental:** complete one piece at a time (scheduling or staging strategy). Each increment may be delivered to the customer.
  - **Iterative:** start with a rough product and refine it, iteratively (rework strategy). Final version only delivered to the customer (although in practice, intermediate versions may be delivered to selected customers to get feedback).

**The painting example.** Each strip shows three frames of the same countryside landscape being painted.

```text
  INCREMENTAL — complete one piece at a time
  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
  │▓▓▓▓▓▓            │  │▓▓▓▓▓▓▓▓▓▓▓▓      │  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  │▓▓▓▓▓▓   (blank)  │  │▓▓▓▓▓▓▓▓▓▓▓▓      │  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  │▓▓▓▓▓▓            │  │▓▓▓▓▓▓▓▓▓▓▓▓      │  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  └──────────────────┘  └──────────────────┘  └──────────────────┘
   left part finished    more finished         whole picture finished

  ITERATIVE — start rough, then refine the whole picture
  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
  │ ~ ~ ~ ~ ~ ~ ~ ~  │  │░░░░░░░░░░░░░░░░░░│  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  │  ~ ~ sketch ~ ~  │  │░░░░░░░░░░░░░░░░░░│  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  │ ~ ~ ~ ~ ~ ~ ~ ~  │  │░░░░░░░░░░░░░░░░░░│  │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│
  └──────────────────┘  └──────────────────┘  └──────────────────┘
   rough sketch of all   whole picture         whole picture
                         refined               finished
```

*Images provided by: Mark Fewster, Grove Software Testing Ltd. Source: Graham (2019)*

- In terms of developing software, a purely iterative model does not produce a working system until the final iteration.
- The incremental approach produces working versions of parts of the system early on and each of these can be released to the customer.
  - The advantage of this is that the customer can gain early benefit from using the deliveries and, perhaps most importantly, the customers can give valuable feedback.
  - This feedback will influence what is done in future increments. Most iterative approaches also incorporate this feedback loop by delivering some (if not all) of the (intermediate) products created by the iterations.

| | Incremental | Iterative |
|---|---|---|
| Strategy | Complete one piece at a time (scheduling or staging strategy) | Start with a rough product and refine it (rework strategy) |
| Delivery | Each increment may be delivered to the customer | Final version only delivered (intermediate versions may go to selected customers for feedback) |
| Working system | Working versions of parts of the system early on | A purely iterative model does not produce a working system until the final iteration |

#### Iterative development models (Figure 2.3)

**Figure 2.3 — Iterative development model.** Three phases sit side by side. Each phase repeats the same five steps: Define, Develop, Build, Test, Implement. Each phase ends in a live implementation.

```text
  ┌──────────── Phase 1 ───────────┬──────────── Phase 2 ───────────┬──────────── Phase 3 ───────────┐
  │ Define│Develop│Build│Test│Implmt│ Define│Develop│Build│Test│Implmt│ Define│Develop│Build│Test│Implmt│
  └───────────────────────────▲────┴───────────────────────────▲────┴───────────────────────────▲────┘
                              │                                │                                │
                              └────────────────────── Live Implementation ──────────────────────┘
```

(*Implmt* = Implement.)

*Source: Graham (2019)*

### 3.1 Testing in incremental and iterative development

- During project initiation, high-level test planning and test analysis occurs in parallel with the project planning and business/requirements analysis.
  - Any detailed test planning, test analysis, test design and test implementation occurs at the beginning of each iteration.
- Test execution often involves overlapping test levels. Each test level begins as early as possible and may continue after subsequent, higher test levels have started.
- There are likely to be fewer entry and exit criteria between activities compared with sequential models. Also, much of the test planning and completion reporting are more likely to occur at the start and end of the project, respectively, rather than at the start and end of each iteration.

- Common issues with iterative and incremental models include:
  - More regression testing
  - Defects outside the scope of the iteration or increment
  - Less thorough testing.
- Because the system is being produced a bit at a time, at any given point there will be some part which is completed in some sense, either an increment or the work that was done iteratively.
- When the next increment or iteration is developed, this will be tested, but it is also important to do regression testing of the parts which have already been developed. The more iterations or increments there are, the more regression testing will be needed throughout development.

- Defects that are found in the part that you are currently testing are dealt with in the usual way, but what about defects found either by regression testing of previously developed parts, or discovered by accident when testing a new part?
- These defects do need to be logged and dealt with, but because they are outside the scope of the current iteration/increment, they can sometimes fall between the cracks and be forgotten, neglected or argued about.
- Examples of iterative and incremental development models are:
  - Rational Unified Process (RUP)
  - Scrum
  - Kanban
  - Spiral (or prototyping)

### 3.2 Rational Unified Process (RUP)

- **RUP is**
  - a software development process framework from Rational Software Development, a division of IBM.
- It consists of four steps:
  1. **Inception:** the initial idea, planning (for example what resources would be needed) and go/no-go decision for development, done with stakeholders.
  2. **Elaboration:** further detailed investigation into resources, architecture and costs.
  3. **Construction:** the software product is developed, including testing.
  4. **Transition:** the software product is released to customers, with modifications based on user feedback.

```text
  Inception ──► Elaboration ──► Construction ──► Transition
```

- In RUP, the increments that are produced, although significantly smaller than what is produced by sequential models, are larger than the increments produced by Agile development (see Scrum below) and would typically take months rather than days or weeks to complete.
  - They might contain groups of related features, for example.

### 3.3 Scrum

- **Scrum is an**
  - Iterative and incremental framework for effective team collaboration, which is typically used in Agile development, the most well-known iterative method.
- Scrum and Agile is based on recognizing that change is inevitable and taking a practical empirical approach to changing priorities.
- Work is broken down into small units that can be completed in a fairly short time (days, a week or two or even a month).
  - The delivery of a unit of work is called a sprint. For software development, a sprint includes all aspects of development for a particular feature or set of small features, everything from requirements (typically user stories) through to testing.

- The development teams in Scrum are small (3 to 9 people) and cross-functional, that is they include people who perform various roles, and often individuals take on different tasks (such as testing) within the team.
- The key roles in the scrum team are:
  - The **Product Owner** represents the business, that is, stakeholders and end users.
  - The **Development team** (which includes testers) makes its own decisions about development, that is, they are self-organizing with a high level of autonomy.
  - The **Scrum Master** helps the development team to do their work as efficiently as possible, by interacting with other parts of the organization and dealing with problems.
    - The Scrum Master is not a manager, but a facilitator for the team.

- A stand-up meeting of typically around 15 minutes is held each day, for example first thing in the morning, to update everyone with progress from the previous day and plan the work ahead.
- At the start of a sprint, in the sprint planning meeting, some features are selected to be implemented, with other features being put on a backlog.
- Acceptance criteria apply to user stories, and are like test conditions, saying what needs to work for the user story to be considered working.
- A definition of done can apply to a user story (which includes but goes beyond satisfaction of the acceptance criteria), but also to unit testing, system testing, iterations and releases.

- After a sprint completes, a sprint retrospective should be held to assess what went well and what could be improved for the next sprint.
- Because development is limited to the sprint duration which is time-boxed, flexibility is in choosing what can be developed in the time.
- Compare that to sequential models, where all the features are selected first, and the time taken to develop all of them is based on that.
- But because the iterations are short, the increments are small, such as a few small features or even a few enhancements or bug fixes.

```text
  backlog ──► sprint planning ──► SPRINT (time-boxed)            ──► sprint retrospective
              (select features)   daily ~15-min stand-up              (what went well,
                                  requirements → … → testing           what to improve)
                                         │                                    │
                                         └──────────── next sprint ◄──────────┘
```

### 3.4 Kanban

- Kanban came from an approach to work in manufacturing at Toyota. It is a way of visualizing work and workflow.
- A Kanban board has columns for different stages of work, from initial idea through development and testing stages to final delivery to users.
- The tasks are put on sticky notes which are moved from left to right through the columns (like an assembly line for cars).
- A key principle of Kanban is to have a limit for work-in-progress activities.
- If we concentrate on one task, we are much more efficient at doing it, so this approach is less wasteful than trying to do little bits of lots of different tasks.
- This focus on eliminating waste makes this a lean approach.

- There is also a strong focus on user and customer needs. Iterations can be a fixed length to deliver a single feature or enhancement, or features can be grouped together for delivery. Kanban can span more than one team’s work (as opposed to Scrum).
- If user stories are grouped by feature, work may span more than one column on the Kanban board, sometimes referred to as swim lanes.

```text
  KANBAN BOARD  (sticky notes move left ──► right)
  ┌────────────┬─────────────┬───────────┬────────────┐
  │ Idea       │ Development │ Testing   │ Delivered  │
  │ [task]     │ [task]      │ [task]    │ [task]     │
  │ [task]     │             │           │ [task]     │
  └────────────┴─────────────┴───────────┴────────────┘
     (example column names; the work-in-progress limit caps tasks per stage)
```

### 3.5 Spiral or Prototyping

- The Spiral model, initially proposed by Boehm [1996] is based on risk. The key driver for the Spiral model is that it is risk-driven.
- There are four steps:
  1. Determine objectives
  2. Identify risks and alternatives
  3. Develop and test
  4. Plan the next iteration
- Prototypes may be developed as a way of addressing risks; these prototypes may be kept and incorporated into later cycles (an incremental approach), they might be discarded (a throw-away prototype), or they may be re-worked as part of the next cycle.

```text
        ┌──► 1. Determine objectives ──► 2. Identify risks and alternatives ──┐
        │                                                                     ▼
  4. Plan the next iteration ◄──────────────────────────────── 3. Develop and test
```

---

## 4. Agile Development

### 4.1 What is Agile Development?

- **Agile software development is**
  - a group of software development methodologies based on iterative and incremental development, where requirements and solutions evolve through collaboration between self-organizing cross-functional teams.
- Most Agile teams use Scrum, as described before. Typical Agile teams consist of 5 to 9 people, and the Agile manifesto describes ways of working that are ideal for small teams, with its emphasis on process and documentation.

> Note: The Agile Manifesto (see 4.2) values individuals and interactions *over* processes and tools, and working software *over* comprehensive documentation. Read "emphasis on process and documentation" as the heavyweight way of working that the Manifesto was written to counter, not as something the Manifesto promotes.

### 4.2 The Agile Manifesto

The Agile manifesto consists of four statements describing what is valued in this way of working:

1. Individuals and interactions over processes and tools
2. Working software over comprehensive documentation
3. Customer collaboration over contract negotiation
4. Responding to change over following a plan

| Valued more | over | Valued less |
|---|---|---|
| Individuals and interactions | over | processes and tools |
| Working software | over | comprehensive documentation |
| Customer collaboration | over | contract negotiation |
| Responding to change | over | following a plan |

### 4.3 Scrum & XP in practice

- While there are several Agile methodologies in practice, the industry seems to have settled on the use of Scrum as an Agile management approach, and Extreme Programming (XP) as the main source of Agile development ideas.
- Some characteristics of project teams using Scrum & XP are:
  - The generation of business stories (a form of lightweight use cases) to define the functionality, rather than highly detailed requirements specifications.
  - The incorporation of business representatives into the development process, as part of each iteration (called a sprint and typically lasting 2 to 4 weeks), providing continual feedback and to define and carry out functional acceptance testing.
  - The recognition that we cannot know the future, so changes to requirements are welcomed throughout the development process, as this approach can produce a product that better meets the stakeholders’ needs as their knowledge grows over time.
  - The concept of shared code ownership among the developers, and the close inclusion of testers in the sprint teams.
  - The writing of tests as the first step in the development of a component, and the automation of those tests before any code is written.
  - Simplicity: building only what is necessary, not everything you can think of.
  - The continuous integration and testing of the code throughout the sprint, at least once a day.

- Software engineering teams are still learning how to apply Agile approaches. Agile approaches cannot be applied to all projects or products, and some testing challenges remain to be surmounted with respect to Agile development.
- However, Agile methodologies are showing promising results in terms of both development efficiency and quality of the delivered code.

---

## 5. Suitable Development Model

The most suitable development model for you may be based on the following:

1. The project goal
2. The type of product being developed
3. Business priorities (for example time to market)
4. Identified product and project risks
