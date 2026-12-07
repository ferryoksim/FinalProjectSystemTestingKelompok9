# Testing and System Implementation — Session 13: Software Implementation

> **About this source:** These are the Session 13 lecture slides, with the slide text kept word for word. Title, agenda and divider slides were removed. The SmartArt diagrams and the book and white-paper figures (the three implementation approaches, the cloud-migration survey chart, the Intel private-cloud diagrams and the phasing table) became lists, tables and ASCII diagrams. Here "implementation" means rolling a system out into operation, not the coding stage.

**Learning outcomes:** LO-3: Apply the testing design plan and tools to the testing process · LO-4: Describe the software implementation strategies.

**References:**
- Marchewka, Jack T. (2015). *Information Technology Project Management: providing measurable organizational value*. Wiley. USA. ISBN: 978-1-118-91101-3.
- Staten, James. 2015. *Onboard The Business To Your Cloud Strategy*. Forrester. (White Paper)
- Enterprise Management Associates (EMA). 2015. *Cloud Migration: Thin Ice or Solid Ground?* (White Paper)
- Intel IT enterprise cloud architecture roadmap paper: http://www.intel.co.id/content/dam/doc/guide/intel-it-enterprise-cloud-architecture-roadmap-paper.pdf
- Web sources: http://searchcio.techtarget.com/definition/infrastructure-management · http://searchnetworking.techtarget.com/definition/networking · http://searchstorage.techtarget.com/definition/storage · http://searchnetworking.techtarget.com/definition/FCAPS · http://searchnetworking.techtarget.com/definition/network-configuration-management · http://www.ictknowledgebase.org.uk/databaseimplementation · http://www.virtualizationpractice.com/topics/virtualization-management/ · http://www.networkworld.com/resources.do?categorySelect=3074&sponsorSelect=-1&rtypeSelect=6 · https://www.hds.com/assets/pdf/datasheet-virtual-infrastructure-implementation-services.pdf · http://www.intel.com/content/www/us/en/cloud-computing/private-cloud-video.html · http://www.networkworld.com/resources.do?categorySelect=3255&sponsorSelect=-1&rtypeSelect=6

**Sub-topics:** Implementation Approaches · Project Closure · Project Evaluation · Infrastructure Management (Supplement) · Network Configuration (Supplement) · Database Implementation (Supplement) · Virtualization (Supplement) · Cloud (Supplement)

---

## 1. Implementation Approaches

### 1.1 System Implementation

- At some point, testing is complete and the project team and project manager then become responsible for ensuring that the product or system is transferred successfully from the development and test environment to the operational environment of the customer or organization.
- This transfer requires a tactical approach that is defined during the planning stages of the project, but the actual implementation activities can be a stressful time for all the stakeholders involved.
- Choosing an inappropriate implementation approach can negatively impact the project’s remaining schedule and budget.
- In general, the project team can take one of three implementation approaches: (a) direct cutover, (b) parallel, and (c) phased.

### 1.2 Direct Cutover

**Figure: Direct cutover** (Source: Marchewka, 2015, p. 307). The old system stops at the target date and the new system starts at that same moment, with no overlap.

```text
                          Target date
                               ┊
  ═══ Old system ═════════════►┊
                               ┊
                               ┊═══ New system ══════════════►
                               ┊
```

- This approach, in short, the old product or system is shut down and the new product or system is released. In general, a target, or release, date is agreed upon and the new product or system simply replaces the old.
- This approach is also appropriate when releasing a new product or system, when quick delivery is critical, or when the existing product or system is so poor that it must be replaced as soon as possible.
- Direct cutover may also be appropriate when a system is not mission critical – that is, the system’s failure will not have a major impact on the organization.

### 1.3 Parallel

**Figure: Parallel** (Source: Marchewka, 2015, p. 308). The new system starts before the target date and runs alongside the old one until the target date, when the old system stops.

```text
                          Target date
                               ┊
  ═══ Old system ═════════════►┊
                               ┊
                ═══ New system ┊══════════════►
                ◄── overlap ──►┊
```

- The parallel approach to implementation allows the old and the new product or system to run concurrently for a time.
- The parallel approach is appropriate when problems or the failure of the product or system can have a major impact on the organization.
- Before switching over completely to the new system, the organization may run both systems concurrently in order to compare the outputs of both systems. This approach provides confidence that the new system is functioning and performing properly before relying on it entirely.

### 1.4 Phased

**Figure: Phased** (Source: Marchewka, 2015, p. 309). The new system is introduced across Phases 1–3, each ending at its own target date, while the old system continues until the last target date.

```text
              Target date    Target date    Target date
                   ┊              ┊              ┊
  ═══ Old system ══┊══════════════┊═════════════►┊
        ═══ New system ═══════════┊══════════════┊═══►
     Phase 1       ┊   Phase 2    ┊   Phase 3    ┊
```

- Following the phased approach, the product or system is released in modules or in different parts of the organization incrementally.
- The phased approach may be appropriate when introducing a software system to different areas of the organizations.
- A phased approach may also allow the project team to learn from its experiences during the initial implementation so that later implementations run more smoothly.

### 1.5 Comparison of Implementation Approaches

| Direct Cutover | Parallel | Phased |
|---|---|---|
| Implementation can be quick | Provides a safety net or backup in case problems are encountered with the implementation of the new product or system | Allows for an organized managed approach for implementing product or system modules in different departments or geographical locations |
| Can be risky if product or system is not fully tested | Can increase confidence in the new product or system when output of old system and new system is compared | Experience with early implementation can guide and make later implementations go more smoothly |
| Places more pressure on the project team | Takes longer and may cost more than direct cutover approach | Takes longer and may cost more than the direct cutover approach, and problems encountered during early phases can impact the overall project schedule and budget |
| | Places more pressure on the customer or users of the product or system | |

| | Direct cutover | Parallel | Phased |
|---|---|---|---|
| When appropriate | New product, quick delivery is critical, existing system very poor, or system not mission critical | Failure would have a major impact on the organization | Introducing a system to different areas of the organization |
| Old and new overlap? | No | Yes, run concurrently and compare outputs | Gradually, module by module or area by area |

---

## 2. Project Closure

### 2.1 Five Circumstances for Ending a Project

| Circumstance | Description |
|---|---|
| **Normal** | A project that ends normally is one that is completed as planned. |
| **Premature** | Occasionally, a project team may be pushed to complete a project early even though the product or system may not include all of the envisioned features or functionality. |
| **Perpetual** | Some projects seem to take on a “life of their own” and are known as runaway, or perpetual, projects. These projects never seem to end. |
| **Failed** | Sometimes projects are just unsuccessful. In general, a project fails if insufficient attention is paid to the people, processes, or technology. |
| **Changed Priorities** | In some circumstances, a project may be terminated as a result of change in priorities. Financial or economic reasons may dictate that resources are no longer available. |

### 2.2 Issues Near Project Completion

- Team members are concerned about future employment
- Bugs still exist
- Resources are running out
- Documentation attains paramount importance
- Promised delivery dates may not be met
- The players may possess a sense of panic

### 2.3 Final Project Report

Reports should include:

- Project summary
  - Project description
  - Project MOV
  - Scope, schedule, budget, and quality objectives
- Comparison of planned versus actual
  - Original scope and history of any approved changes
  - Original scheduled deadline versus actual completion date
  - Original budget versus actual cost of completing the project
  - Test plans and test results
- Outstanding issues
  - Itemized list and expected completion
  - Any ongoing support required and duration
- Project documentation list
  - Product or systems documentation
  - User manuals
  - Training materials
  - Maintenance documentation

### 2.4 Final Meeting and Presentation

```text
  1. Communicating that the project is over
          ▼
  2. Transference of the product or system
          ▼
  3. Acknowledge contributions
          ▼
  4. Getting formal signoff
```

### 2.5 Administrative Closure

Requirements for administrative closure include:

- Verifying that all deliverables and open items are complete
- Verifying the project sponsor or customer’s formal acceptance of the project
- Organizing and archiving all project deliverables and documentation
- Planning for the release of all project resources (i.e., project team members, technology, equipment, facilities)
- Planning for the evaluations and reviews of the project team members and the project itself
- Closing of all project accounts
- Planning a celebration to mark the end of a (successful) project

---

## 3. Project Evaluation

### 3.1 Types of Project Evaluations

There are four types of project evaluations that should be conducted. There should be:

1. An individual review of each team member’s performance by the project manager
2. A project close-out review (sometimes called a postmortem review) by the project manager and project team
3. An audit of the project by an objective and respected outside party
4. An evaluation sometime after the product is released or the system is implemented to determine whether the project achieved its envisioned MOV.

| Evaluation | Who | Focus |
|---|---|---|
| Individual performance review | Project manager, of each team member | Each team member's performance |
| Project close-out (postmortem) review | Project manager and project team | MOV, objectives, deliverables, plans and methodologies, team performance |
| Project audit | An objective, respected outside party | How well the project was managed and executed; professional and ethical conduct |
| Evaluating project success (MOV) | — (sometime after release/implementation) | Whether the project achieved its envisioned MOV |

### 3.2 Individual Performance Review

- Begin with the individual evaluating his/her performance.
- Avoid “why can’t you be more like …?”
- Focus on specific behaviors, not the individual
- Be consistent and fair
- Reviews should provide a consensus on improving performance

### 3.3 Project Close-Out (Postmortem) Review

The focus of this review should include the following:

- Review the initial project’s MOV
- Review the project scope, schedule, budget, and quality objectives
- Review each of the project deliverables
- Review the various project plans and the project and product methodologies
- How well did the project team perform?

### 3.4 Project Audit

- To provide a more objective view of the project, an audit or review by an outside party may be beneficial for uncovering problems, issues, or opportunities for improvement.
- The auditor or audit team should focus on how well the project was managed and executed. This may include the project plans, processes, and methodologies. In addition, the auditor or audit team should assess whether the project manager and team acted in a professional and ethical manner.

### 3.5 Evaluating Project Success – The MOV

- The MOV, or measurable organizational value, was defined at the beginning of the project. It provided the basis for taking on the project and supported many of the decision points throughout the project life cycle.
- Many of the benefits envisioned by the implemented system may require weeks or months before they are realized.
- The evaluation of the project’s MOV may be intimidating – it can be the moment of truth as to whether the project was really a success.
- However, a successful project that brings measurable value to an organization provides a foundation for organizational success.

---

## 4. Infrastructure Management (Supplement)

### 4.1 Infrastructure Management

- For an organization's information technology, infrastructure management (IM) is the management of essential operation components, such as policies, processes, equipment, data, human resources, and external contacts, for overall effectiveness.
- Among other purposes, infrastructure management seeks to:
  - Reduce duplication of effort
  - Ensure adherence to standards
  - Enhance the flow of information throughout an information system
  - Promote adaptability necessary for a changeable environment
  - Ensure interoperability among organizational and external entities
  - Maintain effective change management policies and practices

### 4.2 Categories of Infrastructure Management

| Category | Description |
|---|---|
| **Systems Management** | is the management of the information technology systems in an enterprise. This includes gathering requirements, purchasing equipment and software, distributing it to where it is to be used, configuring it, maintaining it with enhancement and service updates, setting up problem-handling processes, and determining whether objectives are being met. |
| **Network Management** | is the construction, design, and use of a network, including the physical (cabling, hub, bridge, switch, router, and so forth), the selection and use of telecommunication protocol and computer software for using and managing the network, and the establishment of operation policies and procedures related to the network. |
| **Storage Management** | is the management related to data storage usage in the enterprise. Storage has been divided into primary storage (which holds data in memory) and secondary storage (which holds data on hard disks, tapes, and other devices requiring input/output operations). |

---

## 5. Network Configuration (Supplement)

### 5.1 Network Configuration Management

- Network configuration management (NCM) is the process of organizing and maintaining information about all the components of a computer network.
- When a network needs repair, modification, expansion or upgrading, the administrator refers to the network configuration management database to determine the best course of action.
- This database contains the locations and network addresses of all hardware devices, as well as information about the programs, versions and updates installed in network computers.
- Network configuration management tools can be vendor-neutral or vendor-specific. Vendor-neutral tools, by far the more common, are designed for networks containing hardware and programs from multiple suppliers.
- Advantages of network configuration management include:
  - Streamlining the processes of maintenance, repair, expansion and upgrading.
  - Minimizing configuration errors.
  - Minimizing downtime.
  - Optimizing network security.
  - Ensuring that changes made to a device or system do not adversely affect other devices or systems.
  - Rolling back changes to a previous configuration if results are unsatisfactory.
  - Archiving the details of all network configuration changes.

### 5.2 FCAPS

- FCAPS is a network management framework created by the International Organization for Standardization (ISO).
- FCAPS categorizes the working objectives of network management into five levels.
- The five levels are:
  - Fault-management (F),
  - Configuration level (C),
  - Accounting level (A),
  - Performance level (P), and
  - Security level (S).

- At the fault management level, network problems are found and corrected. Potential future problems are identified and steps are taken to prevent them from occurring or recurring.
- With fault management, the network stays operational, and downtime is minimized.
- At the configuration management level, network operation is monitored and controlled. Hardware and programming changes, including the addition of new equipment and programs, modification of existing systems, and removal of obsolete systems and programs, are coordinated.
- At the C level, inventory of equipment and programs is kept and updated regularly.
- The accounting management level, which might also be called the allocation level, is devoted to distributing resources optimally and fairly among network subscribers.
- This makes the most effective use of the systems available, minimizing the cost of operation. The A level is also responsible for ensuring that users are billed appropriately.
- The performance management level is involved with managing the overall performance of the network. Throughput is maximized, network bottlenecks are avoided, and potential problems are identified.
- A major part of the effort is to identify which improvements will yield the greatest overall performance enhancement.
- At the security management level, the network is protected against hackers, unauthorized users, and physical or electronic sabotage.
- The confidentiality of user information is maintained where necessary or warranted.
- Security systems also allow network administrators to control what each individual authorized user can (and cannot) do with the system.

| Level | Name | What happens at this level |
|---|---|---|
| F | Fault management | Network problems found and corrected; future problems prevented; downtime minimized |
| C | Configuration management | Network operation monitored and controlled; hardware/program changes coordinated; inventory kept up to date |
| A | Accounting (allocation) management | Resources distributed optimally and fairly among subscribers; cost minimized; users billed appropriately |
| P | Performance management | Overall network performance managed; throughput maximized; bottlenecks avoided; best improvements identified |
| S | Security management | Network protected against hackers, unauthorized users and sabotage; confidentiality maintained; per-user access control |

---

## 6. Database Implementation (Supplement)

### 6.1 Implementing a Database

- The implementation phase of a database project requires careful management and there are key practical and strategic issues to consider.
- By this stage, you’ve already spent time planning, identified specific requirements, selected a supplier, bought a package, made customizations and identified any necessary improvements to your ICT infrastructure. It’s time to implement your system.
- The key things to remember for a successful implementation are:
  - Take it slowly – rushing leads to error
  - Pay attention to detail
  - Clean up your data before you add it
  - People are your biggest issue (and asset)
  - Evaluate what you do

### 6.2 Installation and the Database Manager

- Before you install the system, make sure your ICT system and infrastructure (server, network, PCs etc.) is up to scratch.
- Will you be able to run all your software at once (databases can be hungry for computer resources)? Nearly is not good enough. Once you’re satisfied, it’s time to install it.
- You must have someone in overall day-to-day charge of the database (often called the Database Manager or Database Administrator).
- They are the first point of call for problems, liaise with the suppliers and keep an eye on issues and developments. They should also link in to senior management and recommend decisions on changes and future expenditure.
  - Appoint them before installation.

### 6.3 People

- A shared database can be a culture shock. Demonstrate what difference the database will make to individuals as well as the organization.
- Listen to needs and concerns. You don’t want people working around the system and not using it. Fear of change is a big issue.
- Set practical, manageable expectations. The first few weeks will be time consuming and problematic. Major benefits take a little while.
- The biggest challenge is when a system offers a big improvement to the organization but may have a negative and demanding impact on specific users.
  - **Key point:** People are the key to an effective database.

### 6.4 Data

- However good your database is, you need to put data in and get information out. It takes time and effort and you’ll probably need a good spring clean of what you have. (If you’ve never had a database before and don’t intend adding old data you can skip this bit).
- List every source of data you have. Your colleagues probably have an Excel spreadsheet each, perhaps a few Access databases, an old ‘main’ database and contacts in Outlook.
- Compile your list, collate the data and clean it up. Imagine moving home – you don’t simply bundle rubbish into boxes and pile it out again. Sort out, clean up and throw away as you go along. A new database won’t sort out bad data or tidy up a poor filing system.
  - **Key point:** Only ever add clean data to a new system.

### 6.5 Data migration

When doing data migration:

- Decide what data structure you want (you’ll probably have done this when you bought the system)
- Check your data (you can do this manually or have suppliers write scripts [small computer programs that match data and ask you to check problems])
- Throw away duplicates (e.g. someone with the same name and three different phone numbers they no longer have) and make sure the data is clean.

### 6.6 Testing

When doing testing:

- For any system, there are two ways to test – use both:
  - **Scripted or structured testing** – you follow a script/process and perform a key task e.g. adding a contact, writing a report or managing an event
  - **Monkey testing** – you try your best to break the system and see what weird and wonderful things it can do (that it shouldn’t)
- You’ll need to write test reports and have someone to manage and oversee testing.
- After testing, you may need to redevelop parts of the system or change your expectations or processes.
  - **Key point:** The time and effort you invest now will pay off quickly. Better to find the problems before you use it for ‘mission critical’ work.

### 6.7 Training

- Most people in your organization probably get by with simple software. Don’t assume they can do the same with your database.
- You need everyone to use it the same way (more or less). Investment in training is key to a successful system because:
  - People are happier with the system and are ‘bought in’ to its success
  - People work more effectively with it (and don’t go back to their spreadsheets)
  - Processes are done the ‘organizational’ way - systematically
  - People are more efficient and better able to get on with their job
    - **Key point:** Don’t ever install a new system without training everyone who needs to use it. The users will rebel and the system will fail within months.

### 6.8 Setting standards

When setting standards:

- The more people who use a system, the more you need standards and agreed processes. It’s important to set these in advance and make sure everyone is signed up and agreed. A simple set of principles will make a huge difference to data quality and performance.
- Databases work best when well set up and maintained and depend absolutely on quality data. You must agree how to manage data.
  - **Key point:** Agree standards and principles and make sure someone senior oversees them.

### 6.9 Go live

- ‘Go live’ is the day you let users loose on the system with real data to use for their day-to-day work. If you can, let one department get to grips with the database at a time - maybe phase the implementation over a few days or even weeks.
- That way if there are any last minute issues, they can be fixed before everyone finds them. There comes a point when the whole organization will change over to the new system. Make sure you’re ready and have a fallback position in case things go wrong.
  - **Key point:** Switch over carefully and be ready to (temporarily) go back to the old way of working if there’s a serious problem.

### 6.10 Support and maintenance

- Just as an ICT system should have a support contract, any serious investment in database technology will need expert help, almost always from the supplier.
- This usually comes in the form of a joint license/support contract (or online help). It can be expensive (from 10 to 20% of the system cost) but is worth it. If it breaks, you may end up with nothing.
- You should also consider:
  - A reporting (change control) process – what changes are wanted or needed and why? Are they improvements or bug fixes?
  - Monitoring and evaluating how the system is working - what could be improved? Do people and processes need to adapt?
  - Identifying changes (opportunities) to working practices in the organization and unexpected issues
  - Longer term support costs for the system to be most effective
  - Maintaining your database champion and project steering group to support the project

```text
  DATABASE IMPLEMENTATION, IN ORDER
  check infrastructure ──► appoint Database Manager ──► install ──► clean + migrate data ──► test (scripted + monkey)
        ──► train everyone ──► agree standards ──► go live (phased, with fallback) ──► support contract + change control
```

---

## 7. Virtualization (Supplement)

### 7.1 Virtualization

- With the current technologies available, virtualization is occurring both inside the IT organization as well as at outsourced hosting providers.
- Virtualization provides a better business value than traditional methods.
- Most businesses are migrating key servers and applications to virtualized environments and these businesses aren’t stopping at one or two of their servers, but are virtualizing the vast majority of them.
- Virtualization is more than just a trend, it’s an integral part of the IT organization’s infrastructure.
  - While virtualization offers organizations the promise of tremendous agility and flexibility at reduced costs, it also includes complexities and requires new ways of monitoring and managing environments.

### 7.2 Virtualization Management

- Virtualization Management covers all aspects of managing a modern virtual or software defined data center.
- This includes:
  - managing across virtualization platforms and clouds,
  - monitoring the performance and availability of the virtualization platforms (hypervisors) and the clouds,
  - monitoring the capacity of the virtualization platforms and clouds,
  - monitoring the performance of the applications running on these platforms and clouds,
  - automatically provisioning these environments,
  - securing these environments, and
  - ensuring that the data in these environments is always protected and available.
- Activities related to virtual infrastructure implementation:
  - Network Configuration
  - Storage Configuration
  - Logical Partitioning Configuration
  - Operating System (OS) Installation
  - System Management Software (existing and future versions of software)
  - Knowledge Transfer

---

## 8. Cloud (Supplement)

### 8.1 Begin to Cloud …

The expected benefits of enterprise private cloud include:

- Increased agility, including significantly reduced provisioning times.
- Greater efficiency, including energy savings, due to better resource utilization.
- High availability with minimal incremental cost, by taking advantage of enhancements to industry-standard hardware and software.
- Improved capacity management, taking advantage of new business intelligence tools.

There are several attributes that distinguish cloud computing from conventional computing. These attributes are:

- On-demand self-service
- Broad network access
- Resource pooling
- Rapid elasticity
- Measured service
- Sharing by multiple tenants

There are three primary categories of cloud computing service:

- **Infrastructure as a service (IaaS).** Computing infrastructure, such as servers, storage, and network, delivered as a cloud service, typically through virtualization.
- **Platform as a service (PaaS).** Platforms that can be used to develop and deploy applications.
- **Software as a service (SaaS).** Software deployed as a hosted service and accessed over the Internet.

```text
  ┌─────────────────────────────────────────────┐
  │ SaaS  software as a hosted service          │  ← accessed over the Internet
  ├─────────────────────────────────────────────┤
  │ PaaS  platforms to develop/deploy apps      │
  ├─────────────────────────────────────────────┤
  │ IaaS  servers, storage, network             │  ← typically through virtualization
  └─────────────────────────────────────────────┘
```

There are four key operational requirements that organizations must meet to operate a private cloud. Today’s technology management teams must:

1. Have standardized operating procedures for the most common tasks in their virtualized environments, such as provisioning, patching, monitoring, and evacuating workloads from the pool;
2. Hand off these standard functions to automation software to drive up the efficiency and predictability of these tasks;
3. Provide a means of self-service to their developers so that the most common requests can be fulfilled rapidly and with as little human intervention as necessary;
4. Be prepared to share the common cloud infrastructure across business units and internal departments, or risk driving down utilization and thwarting any ROI.

### 8.2 Challenges in moving to the public cloud

**Figure: "What are the top three (3) challenges your company has encountered in moving production applications to the public cloud?"** (Source: EMA, 2015, p. 2). A horizontal bar chart of the share of respondents naming each challenge:

| Challenge | Respondents |
|---|---|
| Data migration | 38% |
| Lack of "cloud trained" personnel | 31% |
| Application migration | 31% |
| Difficulty maintaining and documenting information on "what" is hosted "where" | 31% |
| Difficulty deciding which applications/services should be hosted externally | 30% |
| Difficulty integrating on- and off-premise applications | 29% |
| Mgmt tools lack visibility to cloud tiers necessary for troubleshooting | 29% |

Data migration stands out at the top. The other six challenges cluster closely between 29% and 31%.

### 8.3 Private Cloud Architecture

**Figure: Private cloud architecture** (Source: Intel, 2010, p. 3)

```text
  CLOUD USER INTERFACES
  ├── Management Portals: Service Catalog · Security Manager · Service Manager
  ├── Customer Portals: Self-Service
  └── Data Elements: service request · service level agreement · service offerings · service templates · images · reports

  ENTERPRISE CLOUD
  ├── Service Management Platform: service desk · release mgmt · configuration mgmt · capacity mgmt ·
  │                                change mgmt · service-level mgmt · incident and problem mgmt
  ├── Platform as a Service (PaaS): database · analytics · reporting · web · service business · workflow ·
  │                                 presence · contacts · and so on
  ├── Infrastructure as a Service (IaaS)
  │   ├── Application layer: high availability and disaster recovery · load balancing · multi-tenancy ·
  │   │                      virtual machine isolation · aggregation · quality of service
  │   ├── Virtual layer: virtual network · virtual storage · virtual compute
  │   └── Hardware layer: firmware · hardware · server · storage · network
  ├── Security: identity and access mgmt · data protection · security intelligence ·
  │             software, platform and infrastructure security
  ├── Manageability: event mgmt · configuration and compliance · resource provisioning ·
  │                  workload orchestration · service integration
  └── Automation (spans the layers)
           ▲
           │ exchanges data with
           ▼
  DATABASES: change management database · customer relationship management · intrusion detection system ·
             business intelligence · complex event processing · and so on
```

### 8.4 Private Cloud Architecture as a Service

**Figure: Private cloud architecture as a service** (Source: Intel, 2010, p. 5). A single server runs a hypervisor hosting several virtual machines, each with its own OS and applications. Many such servers form a resource pool, connected by a local area network and a storage area network and coordinated by a global virtualization manager and global scheduler.

```text
  ONE SERVER (zoomed in)                         RESOURCE POOL
  ┌───────────┬───────────┬───────────┐          ┌──────────────────────────────────┐
  │ Virtual   │ Virtual   │ Virtual   │          │ Global Virtualization Manager     │
  │ Machine   │ Machine   │ Machine   │          │ and Global Scheduler              │
  │ Apps / OS │ Apps / OS │ Apps / OS │          │            │                     │
  ├───────────┴───────────┴───────────┤   ───►   │   Local Area Network              │
  │            Hypervisor             │          │     │        │        │           │
  ├───────────────────────────────────┤          │  [server] [server] [server] ...   │
  │              Server               │          │     │        │        │           │
  └───────────────────────────────────┘          │   Storage Area Network            │
                                                 └──────────────────────────────────┘
```

### 8.5 Private Cloud Infrastructure Capability Phasing

**Table: Private cloud infrastructure capability phasing** (Source: Intel, 2010, p. 9)

| Area | Near Term | Mid Term | Long Term |
|---|---|---|---|
| Business Transformation | On-demand self-service; Measured services | Automated workflows; Capacity planning transformation | IT business intelligence solutions for enabling business decisions |
| Compute, Resiliency | Default to virtualized; Automated virtual machine restart | Cross-site disaster recovery; Machine Check Architecture Recovery | Lockstep virtual machines; Near-native virtualization performance |
| Storage | Thin-provisioning; Data deduplication; Consolidated backup and restore | Storage resource pools and quality of service; Incremental forever backups and recovery | Solid-state data center; Continuous data protection |
| Network | 10 GbE; Distributed virtual switch | Unified fabric (compute, storage) | 40 GbE |
| Security | Non-production virtual machines in demilitarized zone; Event and access monitoring | Secure live virtual machine migration; Virtual machine isolation | Public cloud federation; Pervasive encryption |
| Management | Infrastructure inventory and health; Basic business intelligence – capitalization, performance, and health; Automated patch/provision | Auto end-to-end life cycle management | Cloud brokerage and federation; Private-public cloud live migration |
| Data Center | Energy savings via virtualization | Cross-platform power and data center management | Near-linear power scaling; Power usage effectiveness improvements |
| Clients | Client virtualization; Mobile business PCs plus handhelds | Expanded small form-factor support | Client-aware services optimized across a range of clients |
