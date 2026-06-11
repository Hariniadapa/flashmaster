from typing import TypedDict


class SampleCard(TypedDict):
    id: str
    question: str
    answer: str
    category: str
    difficulty: str
    times_correct: int
    times_wrong: int
    created_at: str
    last_wrong_at: str


def _make(
    idx: int, q: str, a: str, cat: str, diff: str = "beginner"
) -> SampleCard:
    return {
        "id": f"seed-{idx}",
        "question": q,
        "answer": a,
        "category": cat,
        "difficulty": diff,
        "times_correct": 0,
        "times_wrong": 0,
        "created_at": "2024-01-01T00:00:00",
        "last_wrong_at": "",
    }


_RAW: list[tuple[str, str, str, str]] = [
    # Java
    (
        "What is the difference between JDK, JRE, and JVM?",
        "JDK is the development kit (compiler + JRE). JRE is the runtime environment (libraries + JVM). JVM executes Java bytecode.",
        "Java",
        "beginner",
    ),
    (
        "Why is Java platform-independent?",
        "Java source compiles to bytecode which runs on any JVM, making 'write once, run anywhere' possible.",
        "Java",
        "beginner",
    ),
    (
        "Difference between == and .equals() in Java?",
        "== compares references for objects (or values for primitives). .equals() compares the content/value of objects.",
        "Java",
        "intermediate",
    ),
    (
        "What is the difference between ArrayList and LinkedList?",
        "ArrayList uses a dynamic array (O(1) random access, slow inserts in the middle). LinkedList uses a doubly linked list (O(1) inserts/deletes at known nodes, O(n) random access).",
        "Java",
        "intermediate",
    ),
    (
        "Explain checked vs unchecked exceptions in Java.",
        "Checked exceptions must be declared/handled at compile time (e.g., IOException). Unchecked extend RuntimeException and are not enforced (e.g., NullPointerException).",
        "Java",
        "advanced",
    ),
    (
        "What is the Java Memory Model and what is happens-before?",
        "JMM defines how threads interact through memory. happens-before guarantees memory visibility ordering (e.g., unlock happens-before subsequent lock).",
        "Java",
        "advanced",
    ),
    # Python
    (
        "What is the difference between a list and a tuple?",
        "Lists are mutable; tuples are immutable. Tuples are slightly faster and hashable (usable as dict keys).",
        "Python",
        "beginner",
    ),
    (
        "What are *args and **kwargs?",
        "*args collects extra positional arguments as a tuple, **kwargs collects extra keyword arguments as a dict.",
        "Python",
        "beginner",
    ),
    (
        "Explain Python's GIL.",
        "The Global Interpreter Lock allows only one thread to execute Python bytecode at a time, simplifying memory management but limiting CPU-bound multithreading.",
        "Python",
        "intermediate",
    ),
    (
        "What are decorators in Python?",
        "Functions that take a function and return a new function, used to extend behavior without modifying source. Applied with @decorator syntax.",
        "Python",
        "intermediate",
    ),
    (
        "Difference between deepcopy and shallow copy?",
        "Shallow copy copies the outer object but shares nested references. Deep copy recursively copies all nested objects.",
        "Python",
        "intermediate",
    ),
    (
        "What is a generator and how does yield work?",
        "A generator is a lazy iterator created with yield. yield pauses execution and returns a value, resuming when next() is called.",
        "Python",
        "advanced",
    ),
    # C
    (
        "Difference between malloc and calloc?",
        "malloc(size) allocates uninitialized memory. calloc(n, size) allocates and zero-initializes memory for n elements.",
        "C",
        "beginner",
    ),
    (
        "What is a pointer in C?",
        "A variable that stores the memory address of another variable. Used for dynamic memory, arrays, and passing by reference.",
        "C",
        "beginner",
    ),
    (
        "Difference between #define and const?",
        "#define is a preprocessor macro (text substitution, no type). const is a typed, scoped variable enforced by the compiler.",
        "C",
        "intermediate",
    ),
    (
        "What is a dangling pointer?",
        "A pointer that references freed or out-of-scope memory. Dereferencing it leads to undefined behavior.",
        "C",
        "intermediate",
    ),
    (
        "What is the difference between struct and union?",
        "struct allocates space for all members. union allocates space only for the largest member; all members share the same memory.",
        "C",
        "intermediate",
    ),
    # C++
    (
        "Difference between C and C++?",
        "C is procedural; C++ supports OOP (classes, inheritance, polymorphism), templates, exceptions, and the STL.",
        "C++",
        "beginner",
    ),
    (
        "What is RAII?",
        "Resource Acquisition Is Initialization — resources are tied to object lifetime; destructors release them automatically when the object goes out of scope.",
        "C++",
        "intermediate",
    ),
    (
        "Difference between new/delete and malloc/free?",
        "new/delete call constructors/destructors and are type-safe; malloc/free only allocate raw memory.",
        "C++",
        "intermediate",
    ),
    (
        "What is a virtual function?",
        "A member function declared virtual that supports runtime polymorphism through dynamic dispatch via the vtable.",
        "C++",
        "intermediate",
    ),
    (
        "Difference between unique_ptr, shared_ptr, and weak_ptr?",
        "unique_ptr is exclusive ownership. shared_ptr is shared ownership with reference counting. weak_ptr is a non-owning observer used to break cycles.",
        "C++",
        "advanced",
    ),
    # JavaScript
    (
        "Difference between let, const, and var?",
        "var is function-scoped and hoisted. let and const are block-scoped. const cannot be reassigned (but objects are still mutable).",
        "JavaScript",
        "beginner",
    ),
    (
        "What is the event loop?",
        "JS runtime mechanism that processes the call stack and queues (microtasks/macrotasks) to handle async callbacks single-threadedly.",
        "JavaScript",
        "intermediate",
    ),
    (
        "Difference between == and ===?",
        "== performs type coercion before comparing. === checks both type and value (strict equality).",
        "JavaScript",
        "beginner",
    ),
    (
        "What are closures?",
        "A function bundled with its lexical scope, allowing it to access outer variables even after the outer function returns.",
        "JavaScript",
        "intermediate",
    ),
    (
        "Explain prototypal inheritance.",
        "Objects inherit from other objects via the prototype chain. Property lookups walk up the chain until found or null.",
        "JavaScript",
        "advanced",
    ),
    (
        "What are Promises and async/await?",
        "Promises represent eventual results of async operations. async/await is syntactic sugar over Promises for cleaner async code.",
        "JavaScript",
        "intermediate",
    ),
    # TypeScript
    (
        "What is TypeScript?",
        "A statically-typed superset of JavaScript that compiles to JS, adding optional types, interfaces, generics, and tooling.",
        "TypeScript",
        "beginner",
    ),
    (
        "Difference between interface and type?",
        "Both define shapes. interface is extendable via declaration merging; type is more flexible (unions, intersections, primitives).",
        "TypeScript",
        "intermediate",
    ),
    (
        "What are generics in TypeScript?",
        "Parameterized types that allow functions/classes to work with multiple types while preserving type safety, e.g., function identity<T>(x: T): T.",
        "TypeScript",
        "intermediate",
    ),
    (
        "What is the unknown type?",
        "A type-safe alternative to any. You must narrow it with checks before using it.",
        "TypeScript",
        "advanced",
    ),
    (
        "What are utility types like Partial<T> and Pick<T,K>?",
        "Built-in generics that transform types. Partial makes all props optional; Pick selects a subset of keys; Omit removes keys.",
        "TypeScript",
        "advanced",
    ),
    # MERN Stack
    (
        "What does MERN stand for?",
        "MongoDB, Express.js, React, Node.js — a full-stack JavaScript stack.",
        "MERN Stack",
        "beginner",
    ),
    (
        "How do React and Node communicate in MERN?",
        "React (client) sends HTTP/REST or GraphQL requests to an Express server running on Node, which talks to MongoDB.",
        "MERN Stack",
        "intermediate",
    ),
    (
        "How do you handle authentication in a MERN app?",
        "Commonly with JWTs: server issues a signed token after login; client stores it and sends it as a Bearer token on requests; server verifies it.",
        "MERN Stack",
        "intermediate",
    ),
    (
        "What are common deployment strategies for MERN?",
        "Frontend on Vercel/Netlify, backend on Render/Heroku/AWS, MongoDB on Atlas. Or containerize with Docker and deploy on a single host.",
        "MERN Stack",
        "advanced",
    ),
    # React
    (
        "What is the virtual DOM?",
        "An in-memory representation of the real DOM. React diffs it on updates and patches only what changed for efficiency.",
        "React",
        "beginner",
    ),
    (
        "Difference between state and props?",
        "Props are read-only inputs passed from parent to child. State is component-local mutable data managed with useState.",
        "React",
        "beginner",
    ),
    (
        "What is useEffect used for?",
        "To run side effects (data fetching, subscriptions, DOM updates) after render. The dependency array controls when it re-runs.",
        "React",
        "intermediate",
    ),
    (
        "Why are keys important in lists?",
        "Keys help React identify which items changed/added/removed, enabling efficient reconciliation. Use stable, unique IDs.",
        "React",
        "intermediate",
    ),
    (
        "What is useMemo vs useCallback?",
        "useMemo memoizes a computed value. useCallback memoizes a function reference. Both prevent unnecessary recomputation/re-renders.",
        "React",
        "advanced",
    ),
    (
        "Explain React reconciliation.",
        "The diffing algorithm React uses to compare new and old virtual DOM trees and apply minimal updates to the real DOM.",
        "React",
        "advanced",
    ),
    # Node.js
    (
        "What is Node.js?",
        "A JavaScript runtime built on Chrome's V8 engine for building scalable server-side applications using non-blocking I/O.",
        "Node.js",
        "beginner",
    ),
    (
        "What is the event loop in Node?",
        "A single-threaded loop that handles async callbacks via phases (timers, I/O, poll, check, close) using libuv.",
        "Node.js",
        "intermediate",
    ),
    (
        "Difference between process.nextTick and setImmediate?",
        "process.nextTick fires before the next event loop iteration. setImmediate fires in the check phase of the next iteration.",
        "Node.js",
        "advanced",
    ),
    (
        "What are streams in Node.js?",
        "Abstractions for reading/writing data piece by piece (Readable, Writable, Duplex, Transform). Useful for large files and pipelines.",
        "Node.js",
        "intermediate",
    ),
    (
        "How does Node handle concurrency despite being single-threaded?",
        "It uses non-blocking async I/O via libuv's thread pool, so the main thread is never blocked waiting on I/O.",
        "Node.js",
        "advanced",
    ),
    # Express.js
    (
        "What is Express.js?",
        "A minimal, unopinionated web framework for Node.js providing routing, middleware, and HTTP utilities.",
        "Express.js",
        "beginner",
    ),
    (
        "What is middleware in Express?",
        "Functions with signature (req, res, next) that run during the request lifecycle and can modify req/res or short-circuit by sending a response.",
        "Express.js",
        "intermediate",
    ),
    (
        "How do you handle errors in Express?",
        "Define error-handling middleware with 4 args: (err, req, res, next). Use next(err) to forward errors.",
        "Express.js",
        "intermediate",
    ),
    (
        "How do you secure an Express API?",
        "Use helmet for headers, cors carefully, rate limiting, input validation, parameterized DB queries, and JWT/session auth.",
        "Express.js",
        "advanced",
    ),
    # MongoDB
    (
        "What is MongoDB?",
        "A document-oriented NoSQL database that stores JSON-like BSON documents in collections.",
        "MongoDB",
        "beginner",
    ),
    (
        "Difference between embedding and referencing?",
        "Embedding stores related data inside one document (fast reads, denormalized). Referencing stores ObjectIds and joins via $lookup (normalized).",
        "MongoDB",
        "intermediate",
    ),
    (
        "What is an index in MongoDB?",
        "A data structure (B-tree) that speeds up queries on indexed fields. Covered queries can be answered from the index alone.",
        "MongoDB",
        "intermediate",
    ),
    (
        "What is the aggregation pipeline?",
        "A multi-stage framework ($match, $group, $project, $lookup, $sort) for transforming and analyzing documents.",
        "MongoDB",
        "advanced",
    ),
    (
        "What are replica sets and sharding?",
        "Replica sets provide high availability via primary+secondaries. Sharding partitions data across machines for horizontal scaling.",
        "MongoDB",
        "advanced",
    ),
    # HTML
    (
        "What are semantic HTML elements?",
        "Tags that convey meaning (header, nav, main, article, section, aside, footer) — improves accessibility and SEO.",
        "HTML",
        "beginner",
    ),
    (
        "Difference between block and inline elements?",
        "Block elements take full width and start on a new line (div, p). Inline flow within text and only take needed width (span, a).",
        "HTML",
        "beginner",
    ),
    (
        "What is the DOCTYPE declaration?",
        "<!DOCTYPE html> tells the browser to render in standards mode using HTML5 rules.",
        "HTML",
        "beginner",
    ),
    (
        "Difference between localStorage, sessionStorage, and cookies?",
        "localStorage persists across sessions (~5MB). sessionStorage clears on tab close. Cookies are sent with every HTTP request and capped at ~4KB.",
        "HTML",
        "intermediate",
    ),
    # CSS
    (
        "Difference between Flexbox and Grid?",
        "Flexbox is one-dimensional (row OR column). Grid is two-dimensional (rows AND columns) for full page layouts.",
        "CSS",
        "intermediate",
    ),
    (
        "What is the box model?",
        "Every element is a rectangle of content + padding + border + margin. box-sizing: border-box includes padding and border in width.",
        "CSS",
        "beginner",
    ),
    (
        "Explain CSS specificity.",
        "Inline > IDs > classes/attrs/pseudo-classes > elements/pseudo-elements. Higher specificity wins; ties go to the last rule.",
        "CSS",
        "intermediate",
    ),
    (
        "What are pseudo-classes vs pseudo-elements?",
        "Pseudo-classes target state (:hover, :focus). Pseudo-elements target parts of an element (::before, ::after, ::first-line).",
        "CSS",
        "intermediate",
    ),
    (
        "How does z-index work?",
        "Controls stack order on positioned elements (non-static). Higher z-index renders on top within the same stacking context.",
        "CSS",
        "advanced",
    ),
    # Web Development
    (
        "What is REST?",
        "An architectural style for APIs using stateless HTTP methods (GET, POST, PUT, DELETE) on resource URIs.",
        "Web Development",
        "beginner",
    ),
    (
        "Difference between authentication and authorization?",
        "Authentication verifies identity (who you are). Authorization determines permissions (what you can do).",
        "Web Development",
        "intermediate",
    ),
    (
        "What is CORS?",
        "Cross-Origin Resource Sharing — browser security feature that requires servers to opt-in (via headers) to cross-origin requests.",
        "Web Development",
        "intermediate",
    ),
    (
        "What is the difference between SSR, CSR, and SSG?",
        "SSR renders HTML per request on the server. CSR renders in the browser via JS. SSG pre-renders HTML at build time.",
        "Web Development",
        "advanced",
    ),
    (
        "What is HTTPS and how does TLS work?",
        "HTTPS = HTTP over TLS. TLS uses asymmetric crypto for handshake and key exchange, then symmetric encryption for the session.",
        "Web Development",
        "advanced",
    ),
    # Data Structures
    (
        "What is a hash table?",
        "A key-value structure using a hash function to map keys to buckets. Average O(1) lookup/insert/delete.",
        "Data Structures",
        "beginner",
    ),
    (
        "Difference between a stack and a queue?",
        "Stack is LIFO (push/pop at top). Queue is FIFO (enqueue at rear, dequeue at front).",
        "Data Structures",
        "beginner",
    ),
    (
        "What is a binary search tree?",
        "A binary tree where left subtree < node < right subtree. Average O(log n) search/insert; degenerates to O(n) if unbalanced.",
        "Data Structures",
        "intermediate",
    ),
    (
        "What is a heap?",
        "A complete binary tree satisfying the heap property (max-heap: parent ≥ children). O(log n) insert/extract; used in priority queues.",
        "Data Structures",
        "intermediate",
    ),
    (
        "What is a Trie?",
        "A tree where each node represents a character of a string, used for prefix lookups, autocomplete, and dictionary problems.",
        "Data Structures",
        "advanced",
    ),
    (
        "What is a graph and how is it represented?",
        "A set of vertices and edges. Common representations: adjacency list (space-efficient) or adjacency matrix (fast edge lookup).",
        "Data Structures",
        "intermediate",
    ),
    # Algorithms
    (
        "Time complexity of binary search?",
        "O(log n) — halves the search space each iteration on a sorted array.",
        "Algorithms",
        "beginner",
    ),
    (
        "Difference between BFS and DFS?",
        "BFS uses a queue, explores level by level (shortest path in unweighted graphs). DFS uses a stack/recursion, explores deep first.",
        "Algorithms",
        "intermediate",
    ),
    (
        "What is dynamic programming?",
        "Solving complex problems by breaking them into overlapping subproblems and storing results (memoization or tabulation).",
        "Algorithms",
        "intermediate",
    ),
    (
        "Explain Dijkstra's algorithm.",
        "Greedy single-source shortest path on graphs with non-negative weights. Uses a min-heap; complexity O((V+E) log V).",
        "Algorithms",
        "advanced",
    ),
    (
        "What is the difference between merge sort and quick sort?",
        "Merge sort: O(n log n) worst case, stable, O(n) extra space. Quick sort: O(n log n) avg, O(n²) worst, in-place, not stable.",
        "Algorithms",
        "intermediate",
    ),
    (
        "What is the greedy paradigm?",
        "Make the locally optimal choice at each step hoping for a global optimum. Works for problems with greedy choice property (e.g., MST, Huffman).",
        "Algorithms",
        "advanced",
    ),
    # Object-Oriented Programming (OOP)
    (
        "What are the 4 pillars of OOP?",
        "Encapsulation, Inheritance, Polymorphism, and Abstraction.",
        "Object-Oriented Programming (OOP)",
        "beginner",
    ),
    (
        "Difference between abstraction and encapsulation?",
        "Abstraction hides complexity by exposing only essentials. Encapsulation bundles data + methods and restricts access via visibility modifiers.",
        "Object-Oriented Programming (OOP)",
        "intermediate",
    ),
    (
        "Difference between method overloading and overriding?",
        "Overloading: same name, different signatures, compile-time. Overriding: subclass redefines a parent method, runtime polymorphism.",
        "Object-Oriented Programming (OOP)",
        "intermediate",
    ),
    (
        "What is the SOLID principle?",
        "Single responsibility, Open/closed, Liskov substitution, Interface segregation, Dependency inversion — guidelines for maintainable OO design.",
        "Object-Oriented Programming (OOP)",
        "advanced",
    ),
    (
        "Composition vs Inheritance?",
        "Composition (has-a) is more flexible and avoids tight coupling. Inheritance (is-a) reuses code but creates rigid hierarchies. Prefer composition.",
        "Object-Oriented Programming (OOP)",
        "advanced",
    ),
    # Operating Systems
    (
        "What is a deadlock?",
        "Two+ processes blocked forever, each waiting on resources held by the other. Conditions: mutual exclusion, hold-and-wait, no preemption, circular wait.",
        "Operating Systems",
        "intermediate",
    ),
    (
        "Process vs thread?",
        "Process is an independent program with its own address space. Thread is a lightweight execution unit within a process, sharing memory.",
        "Operating Systems",
        "beginner",
    ),
    (
        "What is virtual memory?",
        "An abstraction giving processes large contiguous memory using paging and disk swap, with page tables mapping virtual to physical pages.",
        "Operating Systems",
        "intermediate",
    ),
    (
        "Difference between paging and segmentation?",
        "Paging divides memory into fixed-size pages. Segmentation divides into variable-size logical segments (code, data, stack).",
        "Operating Systems",
        "advanced",
    ),
    (
        "Explain CPU scheduling algorithms.",
        "FCFS, SJF, Round Robin, Priority, Multilevel Queue. Trade-offs: throughput, latency, fairness, starvation.",
        "Operating Systems",
        "advanced",
    ),
    (
        "What is a semaphore?",
        "A synchronization primitive — an integer with atomic wait/signal operations used to coordinate access to shared resources.",
        "Operating Systems",
        "intermediate",
    ),
    # Database Management Systems (DBMS)
    (
        "What is normalization?",
        "Organizing tables to minimize redundancy. Common forms: 1NF (atomic), 2NF (no partial deps), 3NF (no transitive deps), BCNF.",
        "Database Management Systems (DBMS)",
        "intermediate",
    ),
    (
        "ACID properties?",
        "Atomicity, Consistency, Isolation, Durability — guarantees that DB transactions are reliable.",
        "Database Management Systems (DBMS)",
        "intermediate",
    ),
    (
        "Difference between primary key and unique key?",
        "Primary key uniquely identifies rows and is NOT NULL (one per table). Unique key enforces uniqueness but allows nulls.",
        "Database Management Systems (DBMS)",
        "beginner",
    ),
    (
        "What is indexing?",
        "A data structure (often B+ tree) that speeds up queries on indexed columns at the cost of slower writes and extra storage.",
        "Database Management Systems (DBMS)",
        "intermediate",
    ),
    (
        "Difference between SQL and NoSQL?",
        "SQL is relational with fixed schemas (MySQL, Postgres). NoSQL is flexible schema for scale (MongoDB, Cassandra).",
        "Database Management Systems (DBMS)",
        "beginner",
    ),
    (
        "What are isolation levels?",
        "Read Uncommitted, Read Committed, Repeatable Read, Serializable — control how concurrent transactions see each other's data.",
        "Database Management Systems (DBMS)",
        "advanced",
    ),
    # Computer Networks (CN)
    (
        "Difference between TCP and UDP?",
        "TCP is connection-oriented, reliable, ordered. UDP is connectionless, unreliable, faster — good for streaming/gaming/DNS.",
        "Computer Networks (CN)",
        "beginner",
    ),
    (
        "What are the OSI layers?",
        "Physical, Data Link, Network, Transport, Session, Presentation, Application — 7 layers from bits to app.",
        "Computer Networks (CN)",
        "beginner",
    ),
    (
        "How does DNS work?",
        "Resolves domain names to IPs via recursive/iterative lookups: root → TLD → authoritative nameserver. Cached at multiple levels.",
        "Computer Networks (CN)",
        "intermediate",
    ),
    (
        "What happens when you type a URL in the browser?",
        "DNS lookup → TCP/TLS handshake → HTTP request → server response → browser parses HTML/CSS/JS and renders.",
        "Computer Networks (CN)",
        "intermediate",
    ),
    (
        "Difference between HTTP/1.1 and HTTP/2?",
        "HTTP/2 adds multiplexing, header compression (HPACK), server push, and binary framing — reducing latency.",
        "Computer Networks (CN)",
        "advanced",
    ),
    (
        "What is a 3-way handshake?",
        "TCP connection setup: SYN → SYN-ACK → ACK. Establishes initial sequence numbers and confirms both sides can send/receive.",
        "Computer Networks (CN)",
        "intermediate",
    ),
    # Software Engineering
    (
        "What is the SDLC?",
        "Software Development Life Cycle: requirements, design, implementation, testing, deployment, maintenance.",
        "Software Engineering",
        "beginner",
    ),
    (
        "Difference between Agile and Waterfall?",
        "Waterfall is sequential and rigid. Agile is iterative with short sprints, continuous feedback, and adaptable scope.",
        "Software Engineering",
        "beginner",
    ),
    (
        "What are design patterns?",
        "Reusable solutions to common design problems. Categories: Creational (Singleton, Factory), Structural (Adapter, Decorator), Behavioral (Observer, Strategy).",
        "Software Engineering",
        "intermediate",
    ),
    (
        "What is unit vs integration testing?",
        "Unit tests verify a single function/class in isolation (mocked deps). Integration tests verify multiple components working together.",
        "Software Engineering",
        "intermediate",
    ),
    (
        "Explain CI/CD.",
        "Continuous Integration: auto-build/test on every commit. Continuous Delivery/Deployment: automated release to staging/production.",
        "Software Engineering",
        "advanced",
    ),
    # System Design
    (
        "What is horizontal vs vertical scaling?",
        "Vertical: add resources (CPU/RAM) to one machine. Horizontal: add more machines behind a load balancer. Horizontal is more fault-tolerant.",
        "System Design",
        "intermediate",
    ),
    (
        "What is a load balancer?",
        "A component distributing incoming requests across multiple servers (round-robin, least-connections, IP hash) for scaling and HA.",
        "System Design",
        "intermediate",
    ),
    (
        "What is caching and where is it used?",
        "Storing frequent results in fast storage (Redis, CDN, browser). Reduces latency and DB load. Watch invalidation and consistency.",
        "System Design",
        "intermediate",
    ),
    (
        "Explain the CAP theorem.",
        "In a distributed system you can pick at most 2 of: Consistency, Availability, Partition tolerance. Networks fail, so usually CP or AP.",
        "System Design",
        "advanced",
    ),
    (
        "How would you design a URL shortener?",
        "Generate short hash/base62 ID, store mapping in DB (with index), cache in Redis, redirect via 301/302. Plan for collisions and analytics.",
        "System Design",
        "advanced",
    ),
    (
        "Database sharding vs replication?",
        "Replication copies data across nodes (read scaling, HA). Sharding partitions data by key across nodes (write scaling).",
        "System Design",
        "advanced",
    ),
    # Aptitude
    (
        "If a train 100m long crosses a pole in 10s, what is its speed?",
        "Speed = distance/time = 100/10 = 10 m/s = 36 km/h.",
        "Aptitude",
        "beginner",
    ),
    (
        "Find the next term: 2, 6, 12, 20, 30, ?",
        "42. Differences: 4, 6, 8, 10, 12 — add 12 to 30.",
        "Aptitude",
        "beginner",
    ),
    (
        "A man buys an item for ₹400 and sells it for ₹500. Profit %?",
        "Profit = 100. Profit % = 100/400 × 100 = 25%.",
        "Aptitude",
        "intermediate",
    ),
    (
        "If A can do work in 10 days and B in 15, together?",
        "1/10 + 1/15 = 5/30 = 1/6. So 6 days.",
        "Aptitude",
        "intermediate",
    ),
    (
        "Probability of getting a sum of 7 with two dice?",
        "Favourable: (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) = 6. Total = 36. P = 6/36 = 1/6.",
        "Aptitude",
        "advanced",
    ),
    (
        "Compound interest on ₹1000 at 10% for 2 years?",
        "A = 1000(1.1)² = 1210. CI = 210.",
        "Aptitude",
        "intermediate",
    ),
    # SQL
    (
        "Difference between WHERE and HAVING?",
        "WHERE filters rows before grouping. HAVING filters groups after GROUP BY (used with aggregates).",
        "SQL",
        "beginner",
    ),
    (
        "Difference between INNER, LEFT, RIGHT, FULL JOIN?",
        "INNER: matched rows. LEFT: all left + matches. RIGHT: all right + matches. FULL: all rows from both sides.",
        "SQL",
        "intermediate",
    ),
    (
        "What is a primary key?",
        "A column (or set) that uniquely identifies each row, NOT NULL, with one per table; usually backed by a clustered index.",
        "SQL",
        "beginner",
    ),
    (
        "Difference between DELETE, TRUNCATE, and DROP?",
        "DELETE removes rows (logged, can WHERE). TRUNCATE removes all rows fast (minimally logged). DROP removes the table entirely.",
        "SQL",
        "intermediate",
    ),
    (
        "What is a window function?",
        "Performs calculations across a set of rows related to the current row (ROW_NUMBER, RANK, SUM OVER), without collapsing rows.",
        "SQL",
        "advanced",
    ),
    (
        "Difference between UNION and UNION ALL?",
        "UNION removes duplicates (extra sort). UNION ALL keeps duplicates and is faster.",
        "SQL",
        "intermediate",
    ),
]


# Map verbose / legacy category names from _RAW to the short canonical
# subject names that match the app's subject navigation exactly.
_CATEGORY_REMAP: dict[str, str] = {
    "Data Structures": "DSA",
    "Algorithms": "DSA",
    "Operating Systems": "OS",
    "Database Management Systems (DBMS)": "DBMS",
    "Computer Networks (CN)": "CN",
    "Object-Oriented Programming (OOP)": "OOP",
}


def _canonical_category(cat: str) -> str:
    return _CATEGORY_REMAP.get(cat, cat)


# Additional placement-focused cards to ensure every primary subject
# (DSA, OS, DBMS, CN, OOP, Java, Python) ships with rich default content.
_EXTRA: list[tuple[str, str, str, str]] = [
    # DSA extras
    (
        "What is the time complexity of inserting at the end of a dynamic array (amortized)?",
        "Amortized O(1). Occasional resizing is O(n) but averages out.",
        "DSA",
        "intermediate",
    ),
    (
        "How does a hash collision get resolved?",
        "Two main strategies: separate chaining (linked list / tree per bucket) and open addressing (linear/quadratic probing, double hashing).",
        "DSA",
        "intermediate",
    ),
    (
        "What is a self-balancing BST?",
        "A BST that auto-balances after insert/delete to keep height O(log n). Examples: AVL trees, Red-Black trees.",
        "DSA",
        "advanced",
    ),
    (
        "What's the difference between a min-heap and a max-heap?",
        "In a min-heap parent ≤ children (root is minimum). In a max-heap parent ≥ children (root is maximum).",
        "DSA",
        "beginner",
    ),
    (
        "What is the two-pointer technique?",
        "Using two indices that move through an array (same or opposite directions) to solve problems like pair sums, palindrome checks, and sliding windows in O(n).",
        "DSA",
        "intermediate",
    ),
    (
        "What is the space complexity of a recursive depth first search (DFS) on a graph?",
        "O(V) where V is the number of vertices, due to the recursion stack holding up to V active calls in the worst case.",
        "DSA",
        "intermediate",
    ),
    (
        "What is the difference between a stable and unstable sorting algorithm?",
        "A stable sort maintains the relative order of elements with equal keys. Unstable sorting may rearrange equal key elements.",
        "DSA",
        "intermediate",
    ),
    (
        "What is a circular queue and its primary advantage?",
        "A queue where the last position is connected to the first position. It avoids memory wastage when elements are dequeued.",
        "DSA",
        "intermediate",
    ),
    (
        "Explain the concept of amortized analysis.",
        "Finding the average time taken per operation over a sequence of operations, showing that single expensive operations are rare.",
        "DSA",
        "advanced",
    ),
    (
        "What is the best-case time complexity of Quick Sort and when does it occur?",
        "O(n log n), which occurs when the pivot element always divides the array into two nearly equal halves.",
        "DSA",
        "intermediate",
    ),
    (
        "What is a skip list?",
        "A probabilistic data structure that allows fast search, insertion, and deletion in O(log n) time using hierarchical linked lists.",
        "DSA",
        "advanced",
    ),
    (
        "Explain the difference between Prim's and Kruskal's algorithms for finding Minimum Spanning Trees (MST).",
        "Prim's grows the MST from a starting vertex by picking local minimum edges. Kruskal's sorts all edges globally and avoids cycles.",
        "DSA",
        "advanced",
    ),
    (
        "What is a Red-Black Tree?",
        "A self-balancing binary search tree where each node has a color attribute (Red/Black) ensuring no path is more than twice as long as another.",
        "DSA",
        "advanced",
    ),
    (
        "Explain the Floyd-Warshall algorithm.",
        "An O(V^3) dynamic programming algorithm used to find shortest paths between all pairs of vertices in a weighted graph.",
        "DSA",
        "advanced",
    ),
    (
        "What is a Segment Tree?",
        "A tree data structure used for storing intervals or segments, allowing fast query and update operations on array intervals in O(log n).",
        "DSA",
        "advanced",
    ),
    (
        "What is iterative deepening depth-first search (IDDFS)?",
        "An algorithm that combines the space-efficiency of DFS and the optimal level-order results of BFS by running DFS with increasing depth limits.",
        "DSA",
        "advanced",
    ),
    (
        "What is a Fenwick Tree (Binary Indexed Tree)?",
        "A space-efficient tree structure that supports prefix sum queries and element updates in an array in O(log n) time.",
        "DSA",
        "advanced",
    ),
    (
        "What is the time complexity of building a binary heap from an array of size n?",
        "O(n) time complexity using the bottom-up heapify (Build-Heap) algorithm, rather than O(n log n).",
        "DSA",
        "advanced",
    ),
    (
        "What is the binary search algorithm complexity?",
        "O(log n) time complexity, where the search space is divided in half repeatedly.",
        "DSA",
        "beginner",
    ),
    (
        "Explain Breadth-First Search (BFS) space complexity.",
        "O(V) where V is vertices, as it uses a queue to track level-by-level nodes.",
        "DSA",
        "intermediate",
    ),
    (
        "What is an adjacency matrix representation of a graph?",
        "A 2D array representation of a graph of size V x V, allowing O(1) edge lookups.",
        "DSA",
        "beginner",
    ),
    (
        "What is hash collision separate chaining?",
        "A hash table collision resolution mechanism where each bucket holds a linked list of collided entries.",
        "DSA",
        "intermediate",
    ),
    (
        "Explain bubble sort worst-case time complexity.",
        "O(n^2) when the array is sorted in reverse order.",
        "DSA",
        "beginner",
    ),
    (
        "What is a binary tree post-order traversal order?",
        "Left child, then Right child, then Root node.",
        "DSA",
        "beginner",
    ),
    (
        "What is a complete binary tree?",
        "A binary tree in which every level, except possibly the last, is completely filled, and all nodes are as far left as possible.",
        "DSA",
        "intermediate",
    ),
    (
        "Explain matrix chain multiplication optimization.",
        "A dynamic programming problem to find the most efficient way to multiply a given sequence of matrices.",
        "DSA",
        "advanced",
    ),
    (
        "What is the Bellman-Ford algorithm?",
        "A single-source shortest path algorithm that can handle negative edge weights, running in O(VE) time.",
        "DSA",
        "advanced",
    ),
    (
        "Explain the topological sort in a Directed Acyclic Graph.",
        "A linear ordering of vertices such that for every directed edge uv, u comes before v in the ordering.",
        "DSA",
        "advanced",
    ),
    # OS extras
    (
        "What is context switching?",
        "Saving the state of one process/thread and loading another so the CPU can switch execution. Adds overhead but enables multitasking.",
        "OS",
        "intermediate",
    ),
    (
        "What is thrashing?",
        "When a system spends more time paging memory in/out than executing instructions, drastically reducing performance.",
        "OS",
        "advanced",
    ),
    (
        "What are user mode vs kernel mode?",
        "User mode is restricted; programs cannot directly access hardware. Kernel mode has full privileges. System calls switch from user to kernel.",
        "OS",
        "intermediate",
    ),
    (
        "What is a translation lookaside buffer (TLB)?",
        "A high-speed hardware cache inside the MMU that stores recent virtual-to-physical address translations to speed up memory access.",
        "OS",
        "advanced",
    ),
    (
        "What is critical section and mutual exclusion?",
        "A critical section is code accessing shared resources. Mutual exclusion ensures only one process enters the critical section at a time.",
        "OS",
        "intermediate",
    ),
    (
        "Explain Belady's Anomaly in page replacement algorithms.",
        "For some page-replacement algorithms like FIFO, the page fault rate may increase as the number of allocated page frames increases.",
        "OS",
        "advanced",
    ),
    (
        "What is the difference between hard real-time and soft real-time operating systems?",
        "Hard real-time systems guarantee tasks complete within strict deadlines. Soft real-time systems prioritize critical tasks but allow minor delays.",
        "OS",
        "advanced",
    ),
    (
        "Explain the role of spooling (Simultaneous Peripheral Operations On-Line).",
        "Spooling buffers slow device data on disk so faster processors don't wait for slow peripherals to finish.",
        "OS",
        "intermediate",
    ),
    (
        "What is a system call?",
        "An interface provided by the OS to allow user-space applications to request privileged services from the kernel.",
        "OS",
        "beginner",
    ),
    (
        "What are the conditions that must hold for a deadlock to occur?",
        "Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait.",
        "OS",
        "intermediate",
    ),
    (
        "What is a microkernel?",
        "A minimal kernel design containing only essential services (IPC, memory), running drivers/file-systems in user space for robustness.",
        "OS",
        "advanced",
    ),
    (
        "Difference between preemptive and non-preemptive scheduling?",
        "Preemptive allows the OS to interrupt a running process to run another. Non-preemptive processes run until they finish or block.",
        "OS",
        "intermediate",
    ),
    (
        "What is RAID and its basic purpose?",
        "Redundant Array of Independent Disks. It combines multiple physical hard drives into a single logical unit for redundancy and performance.",
        "OS",
        "intermediate",
    ),
    (
        "What is dynamic linking and how does it differ from static linking?",
        "Static linking resolves all library references at compile time, copying them into the binary. Dynamic linking resolves them at runtime, sharing a single library copy in memory among multiple programs.",
        "OS",
        "intermediate",
    ),
    (
        "What is a page fault and how is it handled by the OS?",
        "A page fault is an interrupt raised by hardware when a program accesses a page mapped in virtual address space but not currently in physical memory. The OS handles it by loading the page from disk into RAM.",
        "OS",
        "intermediate",
    ),
    (
        "Explain the concept of demand paging in OS.",
        "Loading pages into memory only when they are referenced during execution rather than pre-loading everything.",
        "OS",
        "intermediate",
    ),
    (
        "What is a Process Control Block (PCB)?",
        "A data structure in the OS kernel containing information needed to manage a specific process, such as state and program counter.",
        "OS",
        "intermediate",
    ),
    (
        "Explain the Banker's algorithm in OS.",
        "A deadlock avoidance algorithm that simulates resource allocation to test for safe states before granting requests.",
        "OS",
        "advanced",
    ),
    (
        "What is a Zombie Process?",
        "A process that has completed execution but still has an entry in the process table to allow its parent to read its exit status.",
        "OS",
        "intermediate",
    ),
    (
        "What is an Orphan Process?",
        "A running process whose parent process has finished or terminated, typically adopted by the init process.",
        "OS",
        "intermediate",
    ),
    # DBMS extras
    (
        "What is a foreign key?",
        "A column referencing the primary key of another table to enforce referential integrity between rows.",
        "DBMS",
        "beginner",
    ),
    (
        "Difference between clustered and non-clustered indexes?",
        "Clustered defines the physical row order (one per table). Non-clustered is a separate structure pointing to rows (many per table).",
        "DBMS",
        "advanced",
    ),
    (
        "What is a stored procedure?",
        "A precompiled set of SQL statements stored on the DB server, callable by name. Reduces network traffic and centralizes logic.",
        "DBMS",
        "intermediate",
    ),
    (
        "What is transaction rollback?",
        "An operation which returns the database to its previous consistent state before a failed transaction began.",
        "DBMS",
        "intermediate",
    ),
    (
        "Explain the difference between 3NF and BCNF.",
        "BCNF is a stronger form of 3NF. In BCNF, for every functional dependency X -> Y, X must be a super key. 3NF allows prime attributes on the right.",
        "DBMS",
        "advanced",
    ),
    (
        "What is a trigger in a database?",
        "A procedural code block that automatically executes in response to certain events (INSERT, UPDATE, DELETE) on a table.",
        "DBMS",
        "intermediate",
    ),
    (
        "What is the write-ahead logging (WAL) protocol?",
        "A protocol requiring that database modification records are written to persistent log storage before actual changes are applied to data pages.",
        "DBMS",
        "advanced",
    ),
    (
        "What is a candidate key?",
        "A minimal set of attributes that can uniquely identify any tuple in a relational database table.",
        "DBMS",
        "beginner",
    ),
    (
        "Explain Two-Phase Locking (2PL).",
        "A concurrency control protocol ensuring serializability by acquiring locks in the growing phase and releasing them in the shrinking phase.",
        "DBMS",
        "advanced",
    ),
    (
        "What is a dirty read in database transactions?",
        "A situation where a transaction reads data that has been modified by another concurrent transaction but not yet committed.",
        "DBMS",
        "intermediate",
    ),
    (
        "What is a view in SQL?",
        "A virtual table representing the result of a stored query, providing abstraction, security, and simpler complex joins.",
        "DBMS",
        "intermediate",
    ),
    (
        "Difference between super key and candidate key?",
        "A super key is any set of attributes identifying a row. A candidate key is a minimal super key with no redundant attributes.",
        "DBMS",
        "intermediate",
    ),
    (
        "What is structural database integrity?",
        "The validity of primary/foreign key relationships, relational schemas, and data domain constraints enforced by the system.",
        "DBMS",
        "intermediate",
    ),
    (
        "Explain database normalization forms.",
        "Process of organizing fields and tables of a database to minimize redundancy and dependency, dividing into 1NF, 2NF, 3NF, BCNF.",
        "DBMS",
        "intermediate",
    ),
    (
        "What is a NoSQL document database?",
        "A database that stores semi-structured data as documents, usually JSON or BSON formats, like MongoDB.",
        "DBMS",
        "beginner",
    ),
    (
        "What is ACID Atomicity?",
        "Guarantees that each transaction is treated as a single 'unit', which either succeeds completely or fails completely.",
        "DBMS",
        "intermediate",
    ),
    (
        "Explain DBMS isolation level Serializable.",
        "The highest isolation level, executing concurrent transactions in a way that yields the same state as serial execution.",
        "DBMS",
        "advanced",
    ),
    (
        "What is a database transaction checkpoint?",
        "A point at which all dirty pages from the buffer pool are written to disk, reducing recovery time during restarts.",
        "DBMS",
        "advanced",
    ),
    (
        "What is database replication?",
        "The practice of copying data across multiple databases to improve availability, redundancy, and performance.",
        "DBMS",
        "intermediate",
    ),
    (
        "Explain referential integrity constraint in DBMS.",
        "A rule stating that a foreign key value must always reference a valid primary key value in the parent table or be null.",
        "DBMS",
        "intermediate",
    ),
    # CN extras
    (
        "What is an IP address vs a MAC address?",
        "IP is a logical layer-3 address used for routing. MAC is a physical layer-2 hardware address burned into the NIC.",
        "CN",
        "beginner",
    ),
    (
        "What is NAT?",
        "Network Address Translation maps many private IPs to a public IP, conserving IPv4 addresses and adding a small layer of security.",
        "CN",
        "intermediate",
    ),
    (
        "Difference between symmetric and asymmetric encryption?",
        "Symmetric uses the same key to encrypt/decrypt (fast). Asymmetric uses a public/private key pair (slower, used for key exchange).",
        "CN",
        "advanced",
    ),
    (
        "What are the primary functions of ARP (Address Resolution Protocol)?",
        "Resolving a logical Layer-3 IP address to a physical Layer-2 MAC address on local networks.",
        "CN",
        "beginner",
    ),
    (
        "Explain the concept of pipelining in computer networks.",
        "Sending multiple frames or packets before receiving acknowledgment of the first, increasing network throughput (e.g., in TCP).",
        "CN",
        "intermediate",
    ),
    (
        "What is DHCP?",
        "Dynamic Host Configuration Protocol automatically assigns IP addresses, subnet masks, gateways, and DNS configurations to devices on boot.",
        "CN",
        "beginner",
    ),
    (
        "Difference between Hub, Switch, and Router?",
        "Hub floods signals to all ports. Switch forwards frames to specific physical destination ports. Router routes IP packets between networks.",
        "CN",
        "intermediate",
    ),
    (
        "What is a subnet mask?",
        "A 32-bit number used to distinguish the network portion of an IP address from the host portion.",
        "CN",
        "beginner",
    ),
    (
        "What is DNS spoofing?",
        "A malicious attack where altered DNS records are introduced into a DNS resolver cache, redirecting traffic to fraudulent servers.",
        "CN",
        "advanced",
    ),
    (
        "Explain the working of ICMP (Internet Control Message Protocol).",
        "A protocol used by network devices to send error messages and operational information (e.g., ping, traceroute) to the source IP.",
        "CN",
        "intermediate",
    ),
    (
        "What is latency in network communication?",
        "The time delay taken for data packets to travel from the source node to the destination node.",
        "CN",
        "beginner",
    ),
    (
        "What is proxy server?",
        "An intermediary application or server that intercepts and forwards request/response flows between clients and resources for security/caching.",
        "CN",
        "intermediate",
    ),
    (
        "Difference between IPv4 and IPv6?",
        "IPv4 uses 32-bit addresses (approx 4 billion). IPv6 uses 128-bit addresses, resolving address exhaustion and providing better routing headers.",
        "CN",
        "intermediate",
    ),
    (
        "What is the function of the Transport Layer?",
        "Providing end-to-end communication services, including flow control, error recovery, and multiplexing (TCP/UDP).",
        "CN",
        "intermediate",
    ),
    (
        "Explain the DNS system lookup recursive process.",
        "A DNS client queries a recursive resolver, which iterates through Root, TLD, and Authoritative servers to find the IP address.",
        "CN",
        "intermediate",
    ),
    (
        "What is the port number for HTTP vs HTTPS?",
        "HTTP uses port 80, while HTTPS uses port 443 for secure connections.",
        "CN",
        "beginner",
    ),
    (
        "What is CSMA/CD in Ethernet?",
        "Carrier Sense Multiple Access with Collision Detection, a media access control method used to detect collisions in shared bus networks.",
        "CN",
        "advanced",
    ),
    (
        "What is a Gateway in computer networks?",
        "A node on a network that serves as an entrance to another network, converting protocols and routing data packets.",
        "CN",
        "beginner",
    ),
    # OOP extras
    (
        "What is multiple inheritance and the diamond problem?",
        "A class inheriting from two parents with a common ancestor, causing ambiguity. Java solves it via interfaces; C++ uses virtual inheritance.",
        "OOP",
        "advanced",
    ),
    (
        "What is an abstract class?",
        "A class that cannot be instantiated and may contain abstract (unimplemented) methods that subclasses must implement.",
        "OOP",
        "intermediate",
    ),
    (
        "Interface vs abstract class?",
        "Interface is a pure contract (no state, default methods allowed in modern langs). Abstract class can hold state and partial implementation.",
        "OOP",
        "intermediate",
    ),
    (
        "What is polymorphism in OOP?",
        "The ability of different objects to respond to the same message/method call in their own specific way (dynamic/static binding).",
        "OOP",
        "beginner",
    ),
    (
        "Explain dynamic binding vs static binding.",
        "Static binding happens at compile-time (overloading). Dynamic binding happens at run-time (overriding) using vtables.",
        "OOP",
        "intermediate",
    ),
    (
        "What is encapsulation?",
        "Wrapping data and code into a single unit and shielding access via visibility modifiers like private, protected, and public.",
        "OOP",
        "beginner",
    ),
    (
        "Explain aggregation vs composition.",
        "Composition is a strong 'part-of' relationship; the child cannot exist without the parent. Aggregation is a weaker relationship.",
        "OOP",
        "intermediate",
    ),
    (
        "What is a copy constructor?",
        "A special constructor in OOP languages used to initialize a new object using the values of an existing object of the same class.",
        "OOP",
        "intermediate",
    ),
    (
        "What is early binding vs late binding in OOP?",
        "Early binding refers to compile-time polymorphism (overloading), while late binding refers to runtime polymorphism (overriding).",
        "OOP",
        "intermediate",
    ),
    (
        "Explain the Single Responsibility Principle (SRP).",
        "A SOLID principle stating that a class should have one, and only one, reason to change.",
        "OOP",
        "intermediate",
    ),
    # Java extras
    (
        "What is the final keyword in Java?",
        "final variable: cannot be reassigned. final method: cannot be overridden. final class: cannot be subclassed.",
        "Java",
        "beginner",
    ),
    (
        "What are Java collections?",
        "A unified framework of interfaces (List, Set, Map, Queue) and implementations (ArrayList, HashSet, HashMap, LinkedList) for storing groups of objects.",
        "Java",
        "intermediate",
    ),
    (
        "What is the difference between String, StringBuilder, and StringBuffer?",
        "String is immutable. StringBuilder is mutable, not thread-safe (faster). StringBuffer is mutable and thread-safe (synchronized).",
        "Java",
        "intermediate",
    ),
    (
        "What is the difference between final, finally, and finalize in Java?",
        "final restricts variable/method/class alteration. finally is a block executed after try-catch. finalize is a deprecated garbage collector method.",
        "Java",
        "intermediate",
    ),
    (
        "What is a default method in a Java Interface?",
        "An interface method declared with the default keyword, containing an implementation, added in Java 8 to maintain backward compatibility.",
        "Java",
        "intermediate",
    ),
    (
        "Explain Java garbage collection mechanism.",
        "An automatic process managed by the JVM that identifies and deletes unreferenced objects in heap memory to free up space.",
        "Java",
        "intermediate",
    ),
    (
        "What is a functional interface in Java?",
        "An interface containing exactly one abstract method, which can be instantiated using a lambda expression (e.g., Runnable, Consumer).",
        "Java",
        "advanced",
    ),
    (
        "Difference between throw and throws in Java Exception Handling?",
        "throw is used to explicitly throw a single exception. throws is used in a method signature to declare exceptions it might throw.",
        "Java",
        "beginner",
    ),
    (
        "What are Generics in Java and their primary advantage?",
        "Generics allow types to be parameters. They provide compile-time type-safety and eliminate the need for manual type casting.",
        "Java",
        "intermediate",
    ),
    (
        "What is dynamic class loading in Java?",
        "The process of loading classes dynamically at runtime using Class.forName() or ClassLoader.loadClass().",
        "Java",
        "advanced",
    ),
    (
        "What is a record class in modern Java?",
        "Introduced in Java 14, records are immutable data transfer objects with auto-generated constructors, getters, equals, and hashCode.",
        "Java",
        "intermediate",
    ),
    (
        "What is Java volatile keyword?",
        "A field modifier guaranteeing that variable reads/writes go directly to main memory, avoiding cache-coherency thread issues.",
        "Java",
        "advanced",
    ),
    # Python extras
    (
        "Difference between is and == in Python?",
        "== compares values for equality. is checks if two references point to the same object in memory.",
        "Python",
        "beginner",
    ),
    (
        "What is list comprehension?",
        "A concise way to build a list using an expression and an iterable, e.g. [x*x for x in range(5) if x % 2 == 0].",
        "Python",
        "beginner",
    ),
    (
        "What are Python's data types categorized as mutable vs immutable?",
        "Immutable: int, float, str, tuple, frozenset, bool. Mutable: list, dict, set, bytearray.",
        "Python",
        "intermediate",
    ),
    (
        "What are magic methods (dunder methods) in Python?",
        "Special methods prefixed/suffixed with double underscores (like __init__, __str__) that allow customizing class behaviors for built-in operations.",
        "Python",
        "intermediate",
    ),
    (
        "What is a list vs a generator in Python performance?",
        "Lists load all elements in memory immediately. Generators yield elements lazily, consuming very little memory on huge datasets.",
        "Python",
        "intermediate",
    ),
    (
        "Explain Python variable scope and the LEGB rule.",
        "The lookup order for variables: Local, Enclosing, Global, and Built-in scopes.",
        "Python",
        "intermediate",
    ),
    (
        "What is monkey patching in Python?",
        "The process of dynamically modifying or replacing modules, classes, or methods at runtime without altering the original source code.",
        "Python",
        "advanced",
    ),
    (
        "What is the purpose of __slots__ in Python classes?",
        "Optimizes memory by preventing dynamic __dict__ dictionary creation on object instances, allowing only specified attributes.",
        "Python",
        "advanced",
    ),
]


# Reserve placement-prep top-up flashcards per subject. These are appended
# only when the primary content above doesn't already satisfy the minimum
# guarantee, so we never grow the dataset unnecessarily.
_TOPUP: dict[str, list[tuple[str, str, str]]] = {
    "DSA": [
        (
            "What is the time complexity of accessing an element in an array by index?",
            "O(1) — arrays support constant-time random access via base address + offset.",
            "beginner",
        ),
        (
            "What is the difference between an array and a linked list?",
            "Arrays store elements in contiguous memory with O(1) random access. Linked lists use nodes with pointers; O(n) access but O(1) insert/delete at known nodes.",
            "beginner",
        ),
        (
            "What is the time complexity of insertion sort in the worst case?",
            "O(n²) when the array is sorted in reverse order.",
            "beginner",
        ),
        (
            "What is a doubly linked list?",
            "A linked list where each node has pointers to both the next and previous nodes, enabling O(1) bidirectional traversal.",
            "beginner",
        ),
        (
            "What is the time complexity of searching in a balanced BST?",
            "O(log n) on average and worst case for self-balancing trees like AVL or Red-Black.",
            "intermediate",
        ),
        (
            "What is a priority queue?",
            "An abstract data type where each element has a priority; highest (or lowest) priority element is dequeued first. Typically backed by a heap.",
            "intermediate",
        ),
        (
            "What is recursion?",
            "A technique where a function calls itself to solve smaller subproblems. Requires a base case and a recursive case to terminate.",
            "beginner",
        ),
        (
            "What is the difference between recursion and iteration?",
            "Recursion uses function calls and the call stack; iteration uses loops. Recursion can be more elegant but may use more memory.",
            "beginner",
        ),
        (
            "What is the sliding window technique?",
            "A method that maintains a window over a subset of data and slides it to solve subarray/substring problems in O(n).",
            "intermediate",
        ),
        (
            "What is backtracking?",
            "A general algorithmic technique that incrementally builds candidates to a solution and abandons (backtracks) those that fail constraints.",
            "advanced",
        ),
        (
            "What is the difference between DAG and a tree?",
            "A tree is a connected acyclic graph with exactly one path between any two nodes. A DAG is a directed acyclic graph that may have multiple paths.",
            "intermediate",
        ),
        (
            "What is a Disjoint Set Union (Union-Find)?",
            "A data structure that tracks elements partitioned into disjoint sets, supporting near-O(1) union and find with path compression and union by rank.",
            "advanced",
        ),
        (
            "What is the in-order traversal of a binary tree?",
            "Left subtree, root, right subtree — produces sorted order for a BST.",
            "beginner",
        ),
        (
            "What is the time complexity of inserting into a hash table on average?",
            "O(1) average case; O(n) worst case when many collisions occur.",
            "beginner",
        ),
        (
            "What is the longest common subsequence (LCS) problem?",
            "Find the longest subsequence common to two sequences. Solved with DP in O(m*n) time and space.",
            "advanced",
        ),
    ],
    "OS": [
        (
            "What is a kernel?",
            "The core component of an OS that manages system resources, hardware, and provides services to user programs via system calls.",
            "beginner",
        ),
        (
            "What is multitasking?",
            "The OS's ability to run multiple processes/tasks concurrently by rapidly switching the CPU between them.",
            "beginner",
        ),
        (
            "What is a fork() system call in Unix?",
            "Creates a new process by duplicating the calling process. The child process gets a copy of the parent's address space.",
            "intermediate",
        ),
        (
            "What is starvation in process scheduling?",
            "A condition where a process waits indefinitely because higher-priority processes keep being scheduled. Solved using aging.",
            "intermediate",
        ),
        (
            "What is the difference between concurrency and parallelism?",
            "Concurrency is dealing with many tasks at once (interleaved). Parallelism is doing many tasks simultaneously on multiple cores.",
            "intermediate",
        ),
    ],
    "DBMS": [
        (
            "What is a relational database?",
            "A database that organizes data into tables (relations) with rows and columns, with relationships enforced via keys.",
            "beginner",
        ),
        (
            "What is the difference between DDL and DML?",
            "DDL (Data Definition Language) defines schema (CREATE, ALTER, DROP). DML (Data Manipulation Language) modifies data (SELECT, INSERT, UPDATE, DELETE).",
            "beginner",
        ),
        (
            "What is a self-join?",
            "A join where a table is joined with itself, typically using aliases, to compare rows within the same table.",
            "intermediate",
        ),
        (
            "What is database denormalization?",
            "The process of intentionally introducing redundancy into a normalized database to improve read performance.",
            "intermediate",
        ),
        (
            "What is the difference between OLTP and OLAP?",
            "OLTP handles many short online transactions (insert/update). OLAP is for analytical queries on large historical data.",
            "advanced",
        ),
    ],
    "CN": [
        (
            "What is bandwidth?",
            "The maximum rate of data transfer across a network path, measured in bits per second.",
            "beginner",
        ),
        (
            "What is the difference between LAN, WAN, and MAN?",
            "LAN (local), MAN (metropolitan/city), WAN (wide-area, e.g., the internet) — distinguished by geographic scope.",
            "beginner",
        ),
        (
            "What is a firewall?",
            "A network security device that monitors and filters incoming/outgoing traffic based on predetermined security rules.",
            "intermediate",
        ),
        (
            "What is the purpose of TCP's congestion control?",
            "To prevent network congestion by adjusting the rate of data transmission based on network conditions (slow start, congestion avoidance).",
            "advanced",
        ),
        (
            "What is a VPN?",
            "Virtual Private Network — creates a secure encrypted tunnel over a public network, allowing private communication and remote access.",
            "intermediate",
        ),
    ],
    "OOP": [
        (
            "What is an object in OOP?",
            "An instance of a class that bundles state (fields) and behavior (methods) together.",
            "beginner",
        ),
        (
            "What is a class in OOP?",
            "A blueprint for creating objects that defines the structure (attributes) and behavior (methods) shared by all instances.",
            "beginner",
        ),
        (
            "What is the difference between public, private, and protected access modifiers?",
            "public: accessible everywhere. private: accessible only within the class. protected: accessible within the class and its subclasses.",
            "intermediate",
        ),
        (
            "What is a constructor?",
            "A special method called automatically when an object is created, used to initialize the object's state.",
            "beginner",
        ),
        (
            "What is method overriding?",
            "A subclass providing a specific implementation of a method already defined in its parent class — enables runtime polymorphism.",
            "intermediate",
        ),
    ],
    "Java": [
        (
            "What is autoboxing in Java?",
            "Automatic conversion between primitive types (int, double) and their wrapper classes (Integer, Double).",
            "intermediate",
        ),
        (
            "What is the difference between HashMap and Hashtable?",
            "HashMap is not synchronized, allows null keys/values, and is faster. Hashtable is synchronized (thread-safe) and disallows nulls.",
            "intermediate",
        ),
        (
            "What is the difference between abstract class and interface in Java?",
            "Abstract class can have constructors and instance fields and partial implementations. Interface (pre-Java 8) is purely abstract; Java 8+ allows default and static methods.",
            "intermediate",
        ),
        (
            "What is the static keyword in Java?",
            "Marks a member as belonging to the class rather than instances. Static methods/fields can be accessed without creating an object.",
            "beginner",
        ),
    ],
    "Python": [
        (
            "What is the difference between a shallow copy and a deep copy in Python?",
            "Shallow copy (copy.copy) copies the outer object but shares nested references. Deep copy (copy.deepcopy) recursively copies all nested objects.",
            "intermediate",
        ),
        (
            "What is duck typing in Python?",
            "A typing philosophy: 'If it walks like a duck and quacks like a duck, it's a duck.' Behavior is determined by methods/attributes, not explicit type.",
            "intermediate",
        ),
        (
            "What is the difference between range() and xrange() in Python?",
            "In Python 2, range() returned a list and xrange() returned an iterator. In Python 3, range() is a lazy iterator and xrange() was removed.",
            "intermediate",
        ),
    ],
}


_MIN_COUNTS: dict[str, int] = {
    "DSA": 30,
    "OS": 20,
    "DBMS": 20,
    "CN": 20,
    "OOP": 15,
    "Java": 20,
    "Python": 15,
}


def get_sample_cards() -> list[SampleCard]:
    cards: list[SampleCard] = []
    idx = 1
    for q, a, cat, diff in _RAW:
        cards.append(_make(idx, q, a, _canonical_category(cat), diff))
        idx += 1
    for q, a, cat, diff in _EXTRA:
        cards.append(_make(idx, q, a, _canonical_category(cat), diff))
        idx += 1

    # Robust guarantee: ensure each required subject meets its minimum.
    # If a subject is short, append realistic placement-prep flashcards
    # from the reserved top-up pool (and synthesize generic placeholders
    # only if the pool itself is exhausted).
    counts: dict[str, int] = {}
    for c in cards:
        counts[c["category"]] = counts.get(c["category"], 0) + 1

    for subject, minimum in _MIN_COUNTS.items():
        current = counts.get(subject, 0)
        if current >= minimum:
            continue
        pool = list(_TOPUP.get(subject, []))
        pool_idx = 0
        while current < minimum:
            if pool_idx < len(pool):
                q, a, diff = pool[pool_idx]
                pool_idx += 1
            else:
                # Fallback: generate a generic but topical placeholder.
                n = current + 1
                q = f"{subject} placement question #{n}: name a key concept every {subject} interview tests."
                a = f"Review core {subject} fundamentals — definitions, common patterns, and trade-offs frequently asked in placement interviews."
                diff = "intermediate"
            cards.append(_make(idx, q, a, subject, diff))
            idx += 1
            current += 1

    return cards


# Primary placement subjects come first; their names match subject navigation
# and filter chips exactly so clicking a subject always lands on populated cards.
DEFAULT_CATEGORIES: list[str] = [
    "DSA",
    "OS",
    "DBMS",
    "CN",
    "OOP",
    "Java",
    "Python",
    "C",
    "C++",
    "JavaScript",
    "TypeScript",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "Express.js",
    "MongoDB",
    "MERN Stack",
    "Web Development",
    "Software Engineering",
    "System Design",
    "Aptitude",
]