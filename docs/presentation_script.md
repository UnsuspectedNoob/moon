# THE MOON PROGRAMMING LANGUAGE
*Bridging Human-Centric Syntax and High-Performance Execution to Improve Algorithmic Intuition*

* **Author:** Ukpai Munachiso Henry
* **Matriculation Number:** 190805023
* **Supervisor:** Dr. Rukayat Koleoso
* **Institution:** University of Lagos

**Speaker Notes:**
Good day, everyone. My name is Ukpai Munachiso Henry, and today I will be presenting my final year Computer Science project defense. My research introduces "THE MOON PROGRAMMING LANGUAGE", a novel system built to bridge the gap between human-centric syntactic design and high-performance machine execution, ultimately improving how we learn, reason, and teach algorithmic intuition.

---
# Presentation Outline
* Abstract
* Introduction
* Problem Statement
* Aim and Objectives
* Scope
* Literature Review
* Methodology
* Implementation
* Conclusion
* References

**Speaker Notes:**
Our discussion today will follow this outline. I will start with a high-level abstract of the project, move into the introduction and core problem statement, and then outline the aim and scope of the research. From there, we will look at how MOON compares to existing literature, dive into the methodology underpinning the compiler and VM, showcase concrete implementation examples, and wrap up with our conclusions and references.

---
# Abstract
* High-level syntax traditionally suffers from severe runtime overhead
* Fast system languages impose steep cognitive barriers
* MOON introduces a new paradigm: Isomorphic Executable Pseudocode
* Eliminates syntactic friction while maintaining C-level memory efficiency
* Empowers learners to transition from whiteboard to execution instantly

**Speaker Notes:**
To summarize the abstract of this project: in computer science, high-level languages that are easy to read traditionally suffer from severe runtime overhead. Conversely, fast systems languages impose steep cognitive barriers on learners. MOON introduces a new paradigm—Isomorphic Executable Pseudocode. It completely eliminates syntactic friction, allowing natural language phrasing, while maintaining the memory efficiency of a C backend. This empowers learners to seamlessly transition their algorithmic thoughts from the whiteboard directly to execution.

---
# Introduction
* Pedagogical shift in teaching problem-solving
* Algorithms are inherently abstract and language-agnostic
* Transitioning to code introduces machine-specific artifacts
* MOON was developed as an educational catalyst
* Merges the readability of English with rigorous computer science

**Speaker Notes:**
Let's begin with the introduction. Teaching algorithms is a fundamentally abstract and language-agnostic process. However, the moment a student sits at a computer, they are forced to translate their abstract thoughts into machine-specific artifacts. MOON was developed as an educational catalyst to remove this translation phase, merging the readability of natural English with the rigorous constraints of computer science to provide a frictionless learning environment.

---
# Problem Statement
* C-style languages possess "accidental complexity"
* 0-based indexing contradicts natural human counting
* Punctuation noise increases extraneous cognitive load
* Visual block languages (e.g., Scratch) create severe "transfer deficits"
* Bridging the gap from blocks/whiteboards to text remains painful

**Speaker Notes:**
The core problem is what software engineering refers to as "accidental complexity." C-style languages force beginners to deal with 0-based indexing, which contradicts natural human counting, and bombard them with punctuation noise like braces and semicolons. On the other end of the spectrum, visual block languages like Scratch eliminate syntax errors but create severe "transfer deficits" when students are eventually forced to learn text-based coding. Bridging this gap remains one of the most painful aspects of computing education.

---
# Aim and Objectives
* **Aim:** Create a high-performance, executable pseudocode bridge.
* **Objective 1:** Design a natural multi-word phrasal syntax.
* **Objective 2:** Build a fast, Direct-Threaded Virtual Machine.
* **Objective 3:** Ensure strict memory safety and deterministic garbage collection.
* **Objective 4:** Provide robust native tooling (LSP, WebAssembly support).

**Speaker Notes:**
The aim of this project is to architect a high-performance, executable pseudocode bridge. To achieve this, the project had four primary objectives: first, to design a natural, multi-word phrasal syntax; second, to build a fast, Direct-Threaded Virtual Machine capable of executing it; third, to implement strict memory safety with a deterministic garbage collector; and fourth, to provide robust native developer tooling, including a Language Server and WebAssembly support for browsers.

---
# Scope
* **Frontend Parser:** Custom hybrid Top-Down Operator Precedence parser.
* **Backend VM:** Register-sliding bytecode execution engine in C.
* **Standard Library:** Core math, string, and list manipulation modules.
* **Deployment Port:** Emscripten-compiled WebAssembly module.
* **Tooling:** JSON-RPC 2.0 Language Server daemon.

**Speaker Notes:**
The scope of this project encompasses the entire lifecycle of a programming language. It includes the frontend parser utilizing Top-Down Operator Precedence, the backend register-sliding bytecode execution engine written purely in C, and a robust standard library. It also covers modern deployment and developer tools, specifically a WebAssembly port for the browser and a fully functional JSON-RPC 2.0 Language Server daemon for IDE support.

---
# Literature Review: Architecture Comparison

| Metric | MOON | Python 3 | Lua 5 | Scratch 3 |
| :--- | :--- | :--- | :--- | :--- |
| **Syntax** | Phrasal/English | Indented/Keyword | Procedural | Visual Blocks |
| **Array Base** | 1-Based (Bipolar) | 0-Based | 1-Based | 1-Based |
| **Parsing** | Pratt + SigTrie | LL(1) / PEG | Recursive Descent | Serialization |
| **Value Model**| 64-Bit NaN-Boxed | Heap PyObject | 16-Byte Tagged | JS Objects |
| **Execution** | Direct-Threaded | Switch-Case | Switch-Case | Browser Interpreter |

**Speaker Notes:**
In our literature review, we compared MOON against existing languages like Python, Lua, and Scratch. As you can see in this architectural matrix, MOON uniquely combines 1-based bipolar indexing with a natural English syntax. Under the hood, while Python uses heavy Heap-allocated objects and slow switch-case execution, MOON utilizes highly optimized 64-bit NaN-boxing and a Direct-Threaded VM. It provides the accessibility of Scratch but the underlying execution power of C.

---
# Methodology: Parsing Architecture
* Classical parsers struggle with spaced, multi-word identifiers
* **Pratt Parser:** Top-Down Operator Precedence for expressions
* **SigTrie DFA:** Signature Trie for deterministic phrasal resolution
* Achieves linear-time parsing without expensive backtracking
* Dynamic precedence handles complex mathematical operations

**Speaker Notes:**
Moving to the methodology, parsing a language with spaced, multi-word identifiers breaks classical BNF grammars. To solve this, MOON employs a hybrid architecture. It uses a Pratt Parser, which relies on Top-Down Operator Precedence, to handle mathematical expressions dynamically. For the natural phrasal statements, it uses a custom Signature Trie, or SigTrie DFA. This allows the compiler to resolve complex phrases in deterministic linear time without expensive backtracking.

---
# Methodology: Virtual Machine Execution
* **Direct-Threaded Code:** Uses "Computed GOTO" instruction dispatch
* Bypasses the slow central `switch-case` loop bottleneck
* Maximizes CPU Branch Target Buffer (BTB) prediction accuracy
* **NaN-Boxing:** Packs pointers and primitives into 64-bit floats
* Slashes memory footprint and maximizes L1/L2 cache line density

**Speaker Notes:**
For execution, MOON utilizes a Direct-Threaded Virtual Machine. Instead of a slow, centralized switch-case loop that causes CPU pipeline stalls, MOON uses "Computed GOTO" direct threading. This maximizes the hardware Branch Target Buffer prediction accuracy. Furthermore, it employs NaN-Boxing, a technique that exploits IEEE 754 floating-point bits to pack all dynamic values and pointers into a single 64-bit word, drastically slashing the memory footprint and improving cache density.

---
# Methodology: Memory Management
* **Non-Recursive GC:** Gray Stack Mark-and-Sweep Garbage Collector
* Iterative traversal prevents C call-stack overflow crashes
* Safely reclaims dynamically allocated Strings, Lists, and Closures
* Aggressive memory pooling utilized for compiler AST nodes
* Ensures high stability during deep recursive algorithmic workloads

**Speaker Notes:**
Memory management is handled by a custom Non-Recursive Gray Stack Mark-and-Sweep Garbage Collector. Traditional recursive garbage collectors risk overflowing the C call-stack when traversing deeply nested objects. By using an explicit iterative gray stack, MOON prevents these crashes entirely. Combined with aggressive memory pooling for AST nodes, this methodology ensures high stability and memory safety, even during deep recursive algorithmic workloads.

---
# Implementation: Core Syntax
* **1-Based Bipolar Indexing:** Natural counting forward and backward
* **Chained Relational Comparisons:** Mathematically intuitive logic
* **Type Blueprint Hydration:** Structured and readable instantiation

```moon
# Bipolar indexing (1 to N, -1 for end)
let last_item be list[-1]

# Chained comparisons
if 10 < x <= 20:
  show "In range!"
end
```

**Speaker Notes:**
In our implementation, MOON's core syntax immediately reflects its design goals. We implemented 1-Based Bipolar Indexing, meaning arrays start at 1, matching human intuition, and use -1 to access the last element safely. MOON also natively supports chained relational comparisons, allowing students to write `10 < x <= 20` exactly as they would in mathematics, completely removing the need for verbose logical AND operators.

---
# Implementation: Phrasal Subroutines
* Breaks away from rigid `functionName(arg)` structures
* Supports multi-word, spaced identifiers and parameters
* Improves code self-documentation and readability
* Functions read as natural English sentences

```moon
# Natural phrasal subroutine declaration
let calculate (p) interest at (r):
  give p * r
end

# Executing the subroutine
let result be calculate (100) interest at (0.05)
```

**Speaker Notes:**
One of the most notable implementations is the Phrasal Subroutine. Traditional languages force functions into a rigid `name(args)` format. MOON allows for multi-word spaced identifiers. As seen here, you can declare a function like `calculate (p) interest at (r)`. The resulting function call reads like a natural English sentence, drastically improving self-documentation and removing the need for excessive comments.

---
# Implementation: Algorithms (Binary Search)
* Directly maps to standard textbook pseudocode
* No off-by-one errors thanks to 1-based indexing
* Clean conditional branching and variable assignments

```moon
let binarySearch (list, target):
  let low be 1
  let high be list's length
  while low <= high:
    let mid be floor of((low + high) / 2)
    let guess be list[mid]
    if guess == target: give mid
    else if guess > target: set high to mid - 1
    else: set low to mid + 1 end
  end
  give - 1
end
```

**Speaker Notes:**
To demonstrate the "Whiteboard-to-Execution Fidelity", let's look at Binary Search. On a whiteboard, you initialize your lower bound to 1. In MOON, you do exactly the same. Notice how natural the variable assignments and the while-loop read. The 1-based indexing eliminates the off-by-one cognitive overhead usually associated with array bounds calculation. It runs exactly as it reads.

---
# Implementation: Algorithms (Quicksort)
* Leverages 1-based slicing and list comprehensions
* Dynamic array filtering via inline conditionals
* Elegant recursive list concatenation

```moon
let quicksort (list):
  if list's length <= 1: give list end
  let pivot be list[end / 2]
  
  let left be [ for each x in list keep x if x < pivot ]
  let middle be [ for each x in list keep x if x is pivot ]
  let right be [ for each x in list keep x if x > pivot ]

  give quicksort(left) + middle + quicksort(right)
end
```

**Speaker Notes:**
Moving to Quicksort, MOON's expressiveness really shines. We utilized MOON's built-in list comprehensions to dynamically filter the array into three partitions. We use the keyword `end` for bipolar division to elegantly select a pivot. Finally, we concatenate and return the recursively sorted partitions using a simple plus operator. It's concise, readable, and highly powerful.

---
# Implementation: Developer Tooling
* **LSP Daemon:** Embedded JSON-RPC 2.0 Language Server for IDEs
* **Intelligent Error Recovery:** Levenshtein distance typo suggestions
* **Browser Playground:** Compiled to WebAssembly (WASM)
* Tiny 184 KB WASM binary with Asyncify I/O

[INSERT SCREENSHOT HERE: A side-by-side view showing the VSCode IDE with MOON syntax highlighting/LSP hover, and the web-based WASM browser playground.]

**Speaker Notes:**
A language is only as good as its tooling. MOON ships with a built-in Language Server Protocol daemon, providing immediate IDE feedback, and uses Levenshtein distance to catch typos and suggest corrections. Furthermore, the entire interpreter compiles down to a tiny 184-kilobyte WebAssembly binary. As seen on screen, this allows anyone to run and test MOON code natively in their web browser or use full IDE features with zero external dependencies.

---
# Conclusion
* Successfully eliminates syntactic cognitive friction in education
* Bridges the gap between algorithmic thought and machine execution
* **Performance:** 1.79x Geometric Mean Speedup over Python 3.13
* **Memory Safety:** 0 bytes leaked (Valgrind audited), 8.58 MB peak RSS
* Provides a robust, full-stack ecosystem for future learners

**Speaker Notes:**
In conclusion, the MOON programming language successfully eliminates the syntactic cognitive friction that plagues beginner computer science education. It acts as a true bridge between human algorithmic thought and machine execution. And it does this without sacrificing performance—achieving a 1.79x geometric mean speedup over Python 3.13, alongside flawless memory safety with zero leaks and an 8.58 Megabyte peak footprint. It is a robust, full-stack ecosystem ready for future learners.

---
# References
* Stefik, A., & Siebert, S. (2013). An empirical investigation into programming language syntax. *ACM Transactions on Computing Education (TOCE)*.
* Spohrer, J. C., & Soloway, E. (1986). Novice mistakes: Are the folk wisdoms correct?. *Communications of the ACM*.
* van Rossum, G. (1995). *Python Tutorial*. Centrum voor Wiskunde en Informatica (CWI).
* Ertl, M. A., & Gregg, D. (2003). Optimizing indirect branch prediction accuracy in virtual machine interpreters. *ACM SIGPLAN Notices*.

## Thank You. Questions?

**Speaker Notes:**
Here are some of the key academic references that informed this project's research and architectural design. Thank you for your time and attention today. I am now open to any questions you may have regarding the language, the compiler, or the virtual machine.
