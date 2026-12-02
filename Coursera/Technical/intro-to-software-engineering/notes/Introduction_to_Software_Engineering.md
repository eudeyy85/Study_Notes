**Introduction to Software Engineering**

**MODULE 1 \[Software Development Lifecycle\]**

**1.What Is Software Engineering**

- It is the use of scientific methods to design and build software
  systems.

- It uses a systematic approach to gather business needs and build
  software to meet them.

- Software engineering started in the 1960s as a formal discipline.

- Before that, software development was informal and caused the
  "Software Crisis" with buggy, late, and costly software.

- The crisis led to formal methods and tools like CASE to improve
  software development.

- Software engineers design, build, and maintain whole software systems.

- Software developers write code for specific functions inside systems.

- Software engineers work on large projects and consult with clients,
  vendors, and security experts.

KEY TERMS:

- Software engineering - using science to design and build software
  systems. Example: designing a banking app.

- Software Crisis - problems in early software development like bugs and
  delays. Example: projects running late and over budget.

- CASE tools - software tools that help in analysis, coding, testing,
  and managing software projects. Example: debugging tools.

- Software developer - writes code for parts of software. Example:
  coding a login feature.

- Software engineer - plans and builds entire software systems. Example:
  designing the architecture of a website.

**2.** **Introduction to the Software Development Life Cycle**

- SDLC means Software Development Life Cycle.

- It is a process to develop good software on time and within budget.

- The goal is to make software that meets business needs.

- SDLC has phases with their own tasks and results.

- It started in the 1960s because software became complex.

- The first method was called the waterfall method, which is linear.

- Now, SDLC can be iterative to handle changing needs.

- Advantages: clear process, better communication, defined roles, less
  risk, and room for changes.

KEY TERMS:

- SDLC - a step-by-step process to build software. Example: planning,
  design, development phases.

- Waterfall method - a linear way to develop software, one phase after
  another. Example: finish design before coding.

- Iterative approach - repeating cycles to improve software. Example:
  add new features after review.

**3.** **Phases of the Software Development Life Cycle**

- SDLC has six phases: planning, design, development, testing,
  deployment, maintenance.

- Phases are discrete; tasks do not overlap between phases.

- Originally waterfall method (linear), now often iterative to handle
  changing requirements.

- Planning phase: gather, analyze, document, prioritize requirements;
  consider users, purpose, data, compliance, risks, resources, schedule.

- Prototypes may be made in planning to clarify requirements.

- Design phase: use requirements to create software architecture and
  design document; prototypes can be made here too.

- Development phase: coding starts using design document; programming
  tools and languages used.

- Testing phase: code tested manually or automatically; bugs fixed;
  includes unit, integration, system, acceptance testing.

- Deployment phase: software released to production or user acceptance
  testing (UAT).

- Maintenance phase: fix bugs found after deployment, improve UI, add
  enhancements; may start new SDLC cycle.

KEY TERMS:

- SDLC - Software Development Life Cycle, process to develop software.

- Prototype - small model of product to get feedback and clarify
  requirements.

- SRS - Software Requirements Specification, document of all
  requirements.

- Design document - blueprint for developers to build software.

- UAT - User Acceptance Testing, testing by users before full release.

**4.** **Requirements**

- Requirement gathering is a 6-step process to define and solve a
  problem.

- Steps: identify stakeholders, set goals and objectives, elicit
  requirements, document, confirm, prioritize.

- Stakeholders include decision-makers, users, admins, engineers,
  marketing, sales, support.

- Goals are broad outcomes; objectives are specific, measurable actions.

- Elicitation uses surveys, interviews; documentation must be clear.

- Confirm requirements by checking clarity, consistency, completeness;
  get stakeholder approval.

- Prioritize requirements as must-have, highly desired, nice to have.

- Three main documents: User Requirement Specification (URS), Software
  Requirement Specification (SRS), System Requirement Specification
  (SysRS).

KEY TERMS:

- Stakeholders - people affected by the product. Example: users,
  engineers.

- Goals - broad, long-term outcomes. Example: improve customer
  satisfaction.

- Objectives - specific, measurable actions. Example: reduce load time
  by 2 seconds.

- Elicitation - gathering requirements from stakeholders. Example:
  interviews.

- SRS - document listing software functions and performance benchmarks.

- URS - document with user stories answering who, what, why.

- SysRS - document covering whole system needs including hardware and
  policies.

**5.** **Software Development Methodologies**

- Software development uses methodologies to help teams communicate and
  share information.

- Three common methods: Waterfall, V-shape model, Agile.

- Waterfall is sequential: one phase finishes before the next starts.
  Planning is done upfront. Customer sees product late.

- V-shape model looks like a V: left side is verification, right side is
  validation. Testing phases match development phases.

- Agile is iterative: short cycles called sprints (1-4 weeks). Each
  sprint ends with working code and feedback.

- Agile values: individuals and interactions, working software, customer
  collaboration, responding to change.

- Waterfall and V-shape are rigid and hard to change once started. Agile
  is flexible and adapts to changes.

- Agile can be hard to plan budget and schedule because scope changes
  often.

KEY TERMS:

- Waterfall - sequential software development method. Example: finish
  requirements before design.

- V-shape model - sequential with matching testing phases. Example: unit
  testing matches module design.

- Agile - iterative method with short cycles called sprints. Example:
  sprint demo shows working code.

- Sprint - short development cycle in Agile. Example: 2 weeks of work
  ending with feedback.

- MVP (Minimum Viable Product) - basic feature set to test assumptions.
  Example: early product version for feedback.

**6.** **Software Versions**

- Software versions tell us about programs and apps.

- Version numbers show when software was released, updated, or fixed.

- Version numbers can have 2, 3, or 4 parts separated by periods.

- First release might be 1.0, beta versions can be less than 1 like 0.9.

- Some use dates in version numbers, like Ubuntu 18.04.2 (2018 April).

- Semantic versioning has 4 parts: major, minor, patch, build.

- Major = big changes, Minor = small changes, Patch = bug fixes, Build =
  small updates.

- Check version in About or Help section of software.

- Compatibility issues happen between old and new versions.

- Updating software can fix compatibility problems.

- Backwards compatible means old files work with new software.

KEY TERMS:

- Software version - number showing software release and updates.
  Example: 1.0, 0.9, 18.04.2

- Semantic versioning - version system with 4 parts:
  major.minor.patch.build

- Backwards compatible - new software works with old files or systems.

**7.Software Testing**

- Software testing checks if software meets requirements and is
  error-free.

- Test cases verify software functionality with steps, inputs, and
  expected outputs.

- Three types of testing: Functional, Non-functional, Regression.

- Functional testing checks inputs and outputs without looking at code
  (black box).

- Non-functional testing checks performance, security, scalability, and
  availability.

- Regression testing checks that changes or fixes do not break existing
  features.

- Four testing levels: Unit, Integration, System, Acceptance.

- Unit testing tests small code parts by developers.

- Integration testing tests combined modules for errors.

- System testing tests the whole system in a staging environment.

- Acceptance testing checks if software meets user needs, done by
  customers.

KEY TERMS:

- Functional testing - tests software functions without code knowledge.
  Example: checking if login works.

- Non-functional testing - tests software attributes like speed and
  security. Example: testing app under many users.

- Regression testing - tests if recent changes break old features.
  Example: retesting after bug fix.

- Unit testing - tests small code parts. Example: testing a function.

- Integration testing - tests combined code modules. Example: testing
  interaction between login and database.

- System testing - tests complete software product. Example: testing
  full app in staging.

- Acceptance testing - tests if software meets user needs. Example:
  customer testing before release.

**8.** **Software Documentation**

- Software documentation describes what the software is and how to use
  it.

- Documentation formats: written, video, graphical.

- Two main categories: product documentation (software functions) and
  process documentation (how to do tasks).

- Product documentation types: requirements, design, technical, quality
  assurance, user documentation.

- Requirements documentation: written in planning phase, for developers
  and QA, describes features.

- Design documentation: explains how software will be built, includes
  conceptual and technical designs.

- Technical documentation: code comments and working papers explaining
  code.

- Quality assurance documentation: test plans, test cases, strategies,
  traceability matrices.

- User documentation: for end-users, includes FAQs, guides, tutorials.

- Standard Operating Procedures (SOPs): detailed step-by-step
  instructions for specific tasks.

- Documentation must be kept up to date, especially during maintenance
  phase.

KEY TERMS:

- Software documentation - info about software and its use. Example:
  user manuals.

- Product documentation - describes software functions. Example:
  requirements docs.

- Process documentation - describes how to do tasks. Example: SOPs.

- SOP (Standard Operating Procedure) - detailed steps for a task.
  Example: code check-in steps.

- Traceability matrix - maps test cases to requirements. Example: QA
  testing docs.

**9.** **Roles in Software Engineering Projects**

- Software projects have many roles, names vary by method (Agile,
  waterfall) and company.

- Project manager or Scrum master manages project flow and
  communication.

- Stakeholders define requirements and give feedback.

- System or software architect designs the software structure.

- UX designer focuses on user experience and software behavior.

- Developers write code based on design and requirements.

- Testers or QA engineers check software quality and find bugs.

- Site reliability or Ops engineers ensure system reliability and
  automate processes.

- Product manager or owner leads product vision and development.

- Technical writer creates user-friendly documentation.

KEY TERMS:

- Project manager - plans, schedules, budgets, and communicates for the
  project.

- Scrum master - supports team success and communication in Agile.

- Stakeholder - customer or user who defines needs and tests software.

- Software architect - designs software structure and technical details.

- UX designer - designs how users interact with software.

- Developer - writes code to build the software.

- QA engineer - tests software to find bugs.

- Site reliability engineer - manages system reliability and automation.

- Product owner - guides product vision and value.

- Technical writer - writes manuals and guides for users.

**MODULE 2 \[Introduction to Software Engineering\]**

**1.Overview of Web and Cloud Development**

- You start by opening a web browser like Chrome, Edge, Firefox, or
  Safari.

- You type a URL (like www.IBM.com) in the address bar.

- The browser asks the server for the website data.

- The server sends back HTML (structure), CSS (style), and JavaScript
  (interactivity).

- Websites have static content (stored on server) and dynamic content
  (created when requested).

- Cloud apps work like websites but use cloud services for storage and
  processing.

- Front-end is what users see and interact with (HTML, CSS, JavaScript).

- Back-end is server-side, handling logic, data, and security.

- Full-stack developers know both front-end and back-end.

- Developers use code editors and IDEs like VS Code, Visual Studio,
  Eclipse to write and manage code.

KEY TERMS:

- Browser - software to view websites. Example: Chrome.

- URL - website address. Example: www.IBM.com.

- HTML - page structure. Example: headings, paragraphs.

- CSS - page style. Example: colors, fonts.

- JavaScript - page interactivity. Example: buttons, animations.

- Static content - stored on server, same for all users.

- Dynamic content - created on request, can change.

- Front-end - client side, user interface.

- Back-end - server side, logic and data.

- IDE - tool for coding and managing projects. Example: VS Code.

**2.Introduction to Front-End Development**

- Websites have front-end and back-end parts.

- Front-end is what users see and interact with.

- HTML creates the structure of a website (text, links, images,
  buttons).

- CSS styles the website (colors, fonts, layout).

- JavaScript adds interactivity (like login button functionality).

- SASS and LESS are advanced CSS tools for easier styling.

- Websites can be reactive (different for PC and mobile) or responsive
  (resize automatically).

- JavaScript frameworks like Angular, React.js, and Vue.js help build
  fast, interactive websites.

KEY TERMS:

- HTML - structure of a website. Example: text, images, buttons.

- CSS - styles the website. Example: colors, fonts.

- JavaScript - adds interactivity. Example: login button works.

- SASS - advanced CSS with variables and nested rules.

- LESS - another CSS extension, converted to CSS by Less.js.

- Reactive website - shows different versions for different devices.

- Responsive website - resizes automatically to screen size.

- Angular - JavaScript framework by Google for fast HTML rendering.

- React.js - JavaScript library by Facebook for building components.

- Vue.js - flexible JavaScript framework focused on UI.

**3.** **The Importance of Back-End Development**

- Front-end developers create what users see using HTML, CSS, and
  JavaScript.

- Back-end developers manage resources to respond to user requests
  securely.

- Front-end and back-end developers must work closely together.

- Back-end handles data like login info, product searches, and payments.

- Back-end uses APIs, routes, and endpoints to process requests.

- Popular back-end languages include JavaScript (Node.js, Express) and
  Python (Django, Flask).

- Back-end developers work with databases and use SQL and ORM tools.

- Back-end development includes user management, authentication, and
  secure data handling.

KEY TERMS:

- API - code that works with data, usually JSON or XML. Example: API
  connects front-end to back-end.

- Route - path to a website or page that takes user input and shows
  results. Example: /search route shows search results.

- Endpoint - a specific API or route address that handles requests.
  Example: /login endpoint processes login requests.

- ORM (Object Relational Mapping) - tool to connect and query databases
  easily. Example: ORM hides SQL complexity.

**4.** **Pair Programming**

- Pair programming means two developers work together at one computer.

- They can be in the same place or work virtually using video or shared
  screens.

- It is part of Agile development to plan and discuss ideas while
  coding.

- Driver/navigator style: one types code (driver), the other reviews and
  guides (navigator).

- Ping-pong style: one writes a failing test, the other writes code to
  pass it, then swap roles.

- Strong style: the navigator is experienced and drives ideas, the
  driver learns by typing.

- Benefits: share knowledge, improve skills, fewer bugs, better code,
  faster problem solving.

- Challenges: tiring, scheduling issues, one person dominating,
  personality clashes, noisy environment.

KEY TERMS:

- Pair programming - two developers working together on one computer.

- Driver - the person typing the code.

- Navigator - the person reviewing code and guiding the driver.

- Agile development - a way to develop software with teamwork and
  continuous planning.

- Ping-pong style - pair programming with test-driven development,
  swapping roles.

- Strong style - experienced navigator guides, driver learns by typing
  without interrupting.

**5.** **Introducing Application Development Tools**

- Cloud app development is a long process from idea to deployment.

- Tools help developers: Version Control, Libraries, Frameworks.

- Version Control tracks changes by who, when, and order.

- Git and GitHub are popular for storing and managing code.

- Libraries are reusable code collections for specific features.

- Frameworks provide a structure or skeleton for building apps.

- Frameworks control program flow and call your code.

- Frameworks are less flexible but standardize development.

KEY TERMS:

- Version Control - tracks code changes and helps revert to old
  versions. Example: Git.

- Repository - storage place for code files and versions. Example:
  GitHub.

- Library - reusable code for specific functions. Example: jQuery for
  DOM manipulation.

- Framework - a skeleton that controls app structure and flow. Example:
  AngularJS.

- Inversion of Control - framework calls your code, not you calling the
  framework.

- Opinionated Framework - framework with strict rules on code structure
  and workflow.

**6.** **Introduction to Software Stacks**

- Software stack is a set of technologies including software and
  programming languages.

- Developers use stacks to build apps like web and mobile apps.

- Stack layers work together; higher layers serve users, lower layers
  interact with hardware.

- Front-end includes languages, frameworks, UI tools; back-end includes
  languages, servers, OS, databases.

- Technology stack is broader, includes hardware and infrastructure too.

- Simple stack has presentation, business logic, and data layers.

- Examples: Python-Django, Ruby on Rails, ASP.NET, LAMP, MEAN, MEVN,
  MERN.

- MEAN stack uses JavaScript everywhere, good for fast development but
  less for large apps.

- LAMP stack uses Linux, Apache, MySQL, PHP; good for relational data
  but less flexible.

KEY TERMS:

- Software stack - technologies combined to build apps. Example:
  Python-Django stack.

- Front-end - user interface technologies. Example: Angular.js in MEAN
  stack.

- Back-end - server and database technologies. Example: MongoDB in MEAN
  stack.

- Technology stack - software stack plus hardware/infrastructure.
  Example: virtual machines.

- MEAN stack - MongoDB, Express.js, Angular.js, Node.js; all JavaScript.

- LAMP stack - Linux, Apache, MySQL, PHP; open source and widely
  supported.

**MODULE 3 \[Basics of Programming\]**

**1.Interpreted and Compiled Programming Languages**

KEY POINTS:

- Programming languages help us tell computers what to do using
  human-readable code.

- Computers understand machine code, which is binary (1s and 0s).

- Two main types of programming languages: interpreted and compiled.

- Interpreted languages run code through an interpreter that translates
  it to machine code on the fly.

- Examples of interpreted languages: Python, JavaScript, HTML, Lua.

- Compiled languages convert source code into one executable file before
  running.

- Examples of compiled languages: C, C++, C#, Java.

- Compiled programs run faster and are used for bigger, complex tasks
  like operating systems.

KEY TERMS:

- Programming language - a way to write instructions for computers in
  human-readable form.

- Machine code - binary code that computers understand directly.

- Interpreter - a program that translates interpreted language code into
  machine code at runtime.

- Compiler - a program that translates source code into an executable
  file before running.

- Executable file - a file that can be run directly by the computer.

**2.** **Query and Assembly Programming Languages**

- Programming languages are divided into high-level and low-level.

- High-level languages use English-like words, making coding easier and
  faster.

- Examples of high-level languages: SQL (query language), Pascal
  (structured), Python (object-oriented).

- Low-level languages use symbols representing machine code (0s and 1s).

- Examples of low-level languages: assembly languages like ARM, MIPS,
  X86.

- Query languages request or manipulate data in databases using commands
  like SELECT, CREATE, INSERT, UPDATE.

- SQL is the most common query language; others include AQL, CQL,
  Datalog, DMX.

- Assembly languages are specific to CPU types and translated by
  assemblers, one statement equals one machine code instruction.

KEY TERMS:

- High-level language - uses English-like code for easier programming.
  Example: Python.

- Low-level language - uses symbols close to machine code. Example: ARM
  assembly.

- Query language - language to ask or change data in databases. Example:
  SQL.

- CRUD - Create, Read, Update, Delete operations in databases.

- Assembler - tool that converts assembly language to machine code.

- Mnemonic - short code in assembly representing an instruction.
  Example: LDA (Load).

**3.** **Introduction to Programming Concepts - Part 1**

- Identifiers are names used to reference program components like stored
  values, methods, interfaces, or classes.

- Identifiers that store data can be constants or variables.

- Constants have values that do not change during the program. Example:
  Pi, player’s name.

- Variables can change values during program execution. Example: user
  age, high score.

- Containers hold multiple elements to avoid creating many variables.

- Arrays store a fixed number of elements of the same type in order,
  starting at index zero.

- Vectors are dynamic arrays that resize automatically when elements are
  added or removed.

- Arrays are faster and use less memory than vectors because vectors are
  dynamic.

KEY TERMS:

- Identifier - a name for a program component. Example: pi_value,
  cost_price.

- Constant - a fixed value that does not change. Example: Pi = 3.14.

- Variable - a value that can change during program execution. Example:
  user_age.

- Container - holds multiple elements. Example: array, vector.

- Array - fixed size container with elements of the same type. Example:
  int numbers\[6\].

- Vector - dynamic size container that resizes automatically. Example:
  vector\<int\> numbers.

**4.** **Introduction to Programming Concepts - Part 2**

- Functions are modular pieces of code that perform one specific task.

- Functions help break big programs into smaller, manageable parts.

- Functions can be built-in (like If, Else, While, Print) or
  user-defined.

- To use a function, you first define it with a name and code, then call
  it to run.

- Some languages require declaring functions before defining them.

- Objects are key in object-oriented programming (OOP).

- OOP focuses on objects that have properties (data) and methods
  (actions).

- Objects combine data and code, unlike procedural programming which
  separates them.

KEY TERMS:

- Function - reusable code block that does one task. Example: Print
  function shows text.

- Define - create a function with a name and code inside.

- Call (invoke) - run the function to perform its task.

- Object - a data structure with properties and methods. Example: a car
  object has color (property) and drive (method).

- Properties - data stored in an object. Example: color, size.

- Methods - actions an object can do. Example: start, stop.

**MODULE 4 \[Software Architecture, Design, and Patterns\]**

**1.** **Introduction to Software Architecture**

- Software architecture is the organization of the system.

- It acts as a blueprint for programmers to develop software components.

- Architecture defines component interactions, environment, and design
  principles.

- Early design decisions in architecture are hard to change later.

- Architecture addresses non-functional aspects like performance and
  security.

- Good architecture helps communication among team members.

- Architecture influences technology stack and production environment
  choices.

- Artifacts from architecture include Software Design Document (SDD),
  architectural diagrams, and UML diagrams.

KEY TERMS:

- Software architecture - organization and blueprint of software system.

- Tech stack - list of technologies used to build the system.

- SDD (Software Design Document) - technical specs for implementing
  design.

- Architectural diagram - shows components and their interactions.

- UML diagrams - visual notation for structure and behavior.

**2.** **Software Design and Modeling**

- Software design documents structure and behavior before development.

- Modeling shows software parts and their interactions visually.

- Structured design breaks software into modules and sub-modules.

- Modules should be cohesive (related functions together) and loosely
  coupled (minimal impact on each other).

- Behavioral models show what a system does, not how it does it.

- UML (Unified Modeling Language) is a standard way to model software
  visually.

- UML diagrams are structural or behavioral.

- State transition diagrams show system states and events causing state
  changes.

- Interaction diagrams show object communication over time, like
  sequence diagrams.

KEY TERMS:

- Structured design - breaking software into organized modules. Example:
  billing system with insurance verification, submit claim, output
  total.

- Cohesion - grouping related functions in one module.

- Coupling - communication between modules; loose coupling means less
  dependency.

- Behavioral models - describe system actions without internal details.

- UML - standard language for software modeling, independent of
  programming language.

- State transition diagram - shows states and events causing changes.
  Example: patient states in a clinic.

- Interaction diagram - shows object interactions over time. Example:
  patient making an appointment online.

**3.** **Object-Oriented Analysis and Design**

- Object-oriented analysis and design (OOAD) is for planning software
  using object-oriented programming languages like Java, C++, Python.

- Objects have data and behaviors (actions they can do).

- A class is a blueprint or template for objects.

- An object is an instance of a class with specific values.

- Example: Patient class has LastName property; Naya Patel is an object
  with LastName set.

- Class diagrams show classes, their attributes (properties and
  methods), and relationships.

- Subclasses inherit properties and methods from parent classes.

- Example: Nurse, Doctor, Technician are subclasses of Medical
  Personnel; Specialist is a subclass of Doctor.

KEY TERMS:

- Object - an entity with data and behaviors. Example: Naya Patel
  patient object.

- Class - blueprint for objects. Example: Patient class.

- Instance - a specific object created from a class. Example: Naya Patel
  is an instance of Patient.

- Instantiation - creating an object from a class.

- Class diagram - UML diagram showing classes and their relationships.

- Subclass - a class that inherits from another class. Example: Doctor
  subclass of Medical Personnel.

**4.** **Approaches to Application Architecture**

- Component is a unit of functionality in an application.

- Components have 6 characteristics: reusable, replaceable, independent,
  extensible, encapsulated, non-context specific.

- Examples of components: API, data access object, controller.

- Component-based architecture breaks system into logical components.

- Service is like a component but deployed independently and reused by
  many systems.

- Services focus on business needs and have one running instance.

- Service-oriented architecture (SOA) uses loosely coupled services
  communicating over a network.

- Distributed systems run multiple services on different machines but
  appear as one system to users.

KEY TERMS:

- Component - a reusable, independent unit in an application. Example:
  API connecting to a database.

- Service - a deployable unit focusing on business needs, reused by
  multiple systems. Example: credit check service.

- SOA (Service-Oriented Architecture) - architecture where services
  communicate over a network.

- Distributed system - multiple services on different machines working
  together as one system.

- Node - a device on a network running services.

**5.** **Architectural Patterns in Software**

- Architectural pattern is a repeatable solution to a software
  architecture problem.

- 2-tier architecture has client and server. Example: text messaging
  app.

- 3-tier architecture has presentation, application, and data tiers.
  Example: many web apps.

- Peer-to-peer (P2P) architecture has nodes acting as both clients and
  servers. Example: Bitcoin.

- Event-driven architecture uses producers and consumers of events.
  Example: ride-sharing apps.

- Microservices break an app into modular services communicating via
  APIs. Example: social media sites.

- Patterns can be combined, but some are mutually exclusive (e.g., P2P
  and 2-tier).

KEY TERMS:

- Architectural pattern - a common solution to software design problems.
  Example: 2-tier, 3-tier.

- 2-tier architecture - client-server model. Example: text messaging
  app.

- 3-tier architecture - presentation, application, data layers. Example:
  web apps.

- Peer-to-peer - decentralized nodes sharing resources. Example:
  cryptocurrency.

- Event-driven - system reacts to events. Example: ride-sharing apps.

- Microservices - modular services communicating via APIs. Example:
  social media.

**6.** **Application Deployment Environments**

- Application environment means hardware and software needed to run an
  app.

- Includes app code, software stack, OS, network, hardware.

- Pre-production environments: development, QA (testing), staging.

- Development is where coding happens, often on developer's computer.

- QA is for testing app components by QA team.

- Staging is like production but not for real users.

- Production environment runs app for all users, handles load, security,
  reliability, scalability.

- Deployment options: on-premises (in-house hardware), public cloud,
  private cloud, hybrid cloud.

- Public cloud is shared hardware over internet (AWS, Azure, Google
  Cloud).

- Private cloud is exclusive for one organization, more secure.

- Hybrid cloud mixes public and private clouds.

KEY TERMS:

- Application environment - hardware and software to run an app.
  Example: development, QA, staging, production.

- Development environment - where coding happens, often developer's
  workstation.

- QA environment - testing platform for quality assurance team.

- Staging environment - close to production but not for users.

- Production environment - live environment for all users, handles load
  and security.

- On-premises deployment - app runs on company’s own hardware.

- Public cloud - shared cloud infrastructure over internet.

- Private cloud - cloud infrastructure for one organization only.

- Hybrid cloud - mix of public and private clouds.

**7.** **Production Deployment Components**

- Production deployment uses an n-tier architecture with multiple tiers.

- Top tier: Presentation tier with front-end client apps.

- Behind a firewall are web tier, application server tier, and data
  tier.

- Firewall blocks unwanted traffic and protects internal network.

- Load balancers distribute traffic to multiple servers to avoid
  overload.

- Web servers deliver web pages and content to clients.

- Application servers run business logic and provide apps to clients.

- Proxy servers sit between tiers to manage requests and improve
  security.

- Database servers store and manage data with a database management
  system.

KEY TERMS:

- Firewall - security device that blocks or allows network traffic.
  Example: stops hackers from entering internal network.

- Load balancer - device that spreads traffic across servers. Example:
  prevents one server from getting too busy.

- Web server - delivers web content like pages and images. Example:
  responds to browser requests.

- Application server - runs business logic and serves apps to clients.
  Example: handles transactions and data changes.

- Proxy server - intermediate server that manages requests between
  tiers. Example: can cache data or act as firewall.

- Database server - stores and controls data using DBMS. Example:
  connects apps to stored data.

**MODULE 5 \[Job Opportunities and Skillsets in Software Engineering\]**

**1.** **What Does a Software Engineer Do?**

- Software engineers use engineering, math, and computing to design and
  build software that solves real problems.

- Types of software include desktop apps, web apps, mobile apps, games,
  operating systems, and network controllers.

- Technologies used include programming languages, development
  environments, frameworks, libraries, databases, and servers.

- Two main categories: Back-end engineers build systems and networks;
  Front-end engineers build user interfaces.

- Software engineers work on off-the-shelf software, custom software for
  clients, or internal software for their organization.

- Tasks include designing software from user needs, writing and testing
  code, optimizing programs, maintaining software, documenting code, and
  presenting systems.

- Junior engineers focus on coding and testing; senior engineers handle
  planning and design of multiple areas.

- DevOps engineers also deploy and integrate code into infrastructure.

**2.** **Job Outlook for Software Engineers**

- Demand for software engineers is high because almost all industries
  need software to compete and grow.

- Companies need apps and websites for internal use and customer
  interaction.

- Internet of Things increases need for software interacting with
  products.

- Software updates and competition require continuous work from software
  engineers.

- US Bureau of Labor Statistics predicts 22% job growth for software
  developers from 2020 to 2030.

- Salaries range from \$90,000 for juniors to \$120,000+ for experienced
  engineers in the USA.

- Work hours can be flexible but may increase near product releases.

- Employment options include full-time, part-time, internships,
  contracting, freelancing, and volunteering.

**3. Career Paths in Software Engineering**

- Software engineering career paths usually go two ways: technical or
  management.

- Technical path focuses on coding and solving problems.

- Management path focuses on leading teams and projects.

- Entry-level job: Junior Software Engineer or Associate Software
  Engineer. You write small software parts and learn a lot.

- Next step: Software Engineer. You work more independently, break big
  tasks into smaller ones, and may mentor juniors.

- Then: Senior Software Engineer. You handle whole projects, review
  code, and solve complex problems.

- Technical path continues to Staff Software Engineer, Principal
  Engineer, or Technical Architect with more responsibility for design
  and processes.

- Management path goes to Technical Lead, Engineering Manager, Director
  of Engineering, and Chief Technology Officer (CTO).

- Skills from software engineering can lead to other roles like
  technical sales, data engineer, data scientist, or software tester.
