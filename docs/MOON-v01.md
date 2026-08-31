**THE MOON PROGRAMMING LANGUAGE:\
BRIDGING HUMAN-CENTRIC SYNTAX AND HIGH-PERFORMANCE EXECUTION TO IMPROVE
ALGORITHMIC INTUITION**

**SUBMITTED BY**

**UKPAI, MUNACHISO HENRY**

**190805023**

**A PROJECT SUBMITTED IN PARTIAL FULFILMENT OF THE REQUIREMENTS FOR THE
AWARD OF THE BACHELOR OF SCIENCE DEGREE IN COMPUTER SCIENCE, FACULTY OF
COMPUTING AND INFORMATICS, UNIVERSITY OF LAGOS**

**AUGUST 2026**

[]{#_Toc238824311 .anchor}DECLARATION

I, Ukpai Munachiso Henry, do hereby declare that this project titled
*"THE PROGRAMMING LANGUAGE: BRIDGING HUMAN-CENTRIC SYNTAX AND
HIGH-PERFORMANCE EXECUTION TO IMPROVE ALGORITHMIC INTUITION"* is the
result of my own independent research and investigation carried out in
the Department of Computer Science, Faculty of Computing and
Informatics, University of Lagos.

I declare that this work has not been previously submitted, in whole or
in part, to any institution or university for the award of any degree,
diploma, or qualification. All sources consulted during this research
have been duly acknowledged and cited in accordance with established
academic conventions.

Where the work of others has been drawn upon, it has been clearly
referenced and distinguished from my own original contribution. I accept
full responsibility for the content of this project.

Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date:
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

[]{#_Toc237872641 .anchor}CERTIFICATION

This project report titled *"THE MOON PROGRAMMING LANGUAGE: BRIDGING
HUMAN-CENTRIC SYNTAX AND HIGH-PERFORMANCE EXECUTION TO IMPROVE
ALGORITHMIC EXECUTION"* was carried out by Ukpai Munachiso Henry in
partial fulfilment for the award of Bachelor of Science degree of
Computer Science, Department of Computer Science, Faculty of Computing
and Informatic under my supervision.

+:-------------------------------+-------------------------------------:+
| \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_       |
|                                |                                      |
| Ukpai, Munachiso Henry         | Date                                 |
|                                |                                      |
| Student                        | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_       |
|                                |                                      |
| \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date                                 |
|                                |                                      |
| Dr. Rukayat Koleoso            |                                      |
|                                |                                      |
| Supervisor                     |                                      |
+--------------------------------+--------------------------------------+
| \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | ­­­\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_       |
|                                |                                      |
| Head of Department             | Date                                 |
+--------------------------------+--------------------------------------+

[]{#_Toc237872642 .anchor}DEDICATION

This project is dedicated to everyone who has truly believed in me,
supported my journey, and invested in my growth, I wouldn\'t be here
without each one of you.

To my family, whose love and sacrifice made this possible, and to my
course mates, running this final lap with me, see you all on the other
side.

To anyone at all setting out to learn a new programming language, this
is my contribution to making your journey a little less daunting.

[]{#_Toc237872643 .anchor}ACKNOWLEDGEMENTS

All credit and thanks must, first, be to God, whose grace, sustenance,
and direction have been the very backbone of each step of this journey.
Without His faithfulness, this project could not exist and neither could
I.

I am deeply appreciative to my supervisor, Dr. Rukayat Koleoso, who
guided, PATIENTLY worked with me, and offered constructive feedback on
this project. Her skill and readiness to engage with the work on all
levels have given it a lot more shape and direction. I am very grateful
to her for the time and attention she invested.

I wish to thank the faculty and staff of the Department of Computer
Science, Faculty of Computing and Informatics, University of Lagos, who
successfully created an atmosphere that encourages learning, critical
thinking and research.

To my family, my parents and siblings, your uncompromising support,
encouragement and sacrifice have seen me through it all. I cannot
express my gratitude enough, for all that you have given and are giving,
for your love and care.

To my friends and coursemates who provided me with encouragement,
discussions, and kept me moving at hard times, I really appreciate you
all. Your presence during this period and the last few years has meant
more than you would come to know.

[]{#Xcf5a47e58bc1904a31485e5e79515719f7d4902 .anchor}ABSTRACT

One of the problems with traditional programming languages is that they
can come with a lot of syntax that students new to computer science
concepts may find unusual and sometimes daunting. *Pseudocode* on the
other hand, is very easy to read, but is still completely
non-executable. This project aims to fill this void by creating *MOON*:
a custom, bytecode-compiled programming language with stack-based
virtual machine written entirely in the C programming language. The
primary motivation was to successfully process a more human-like
multi-word natural-language syntax in a timely manner. This is
accomplished by a hybrid parser which combines Top-Down Operator
Precedence with a Signature Prefix Trie. Then a one-pass compiler
translates this human-readable code into an optimized 61-opcode
instruction-set for the process virtual machine. The virtual machine has
very low execution overhead under the hood, with a custom mark-and-sweep
garbage collector, NaN-tagged memory representation. The system is shown
to peak to less than 9MB of memory under the most complex features it
runs, such as union types and structural hydration. Plus, a WebAssembly
cross-compilation pipeline allows for the whole environment to run
natively, right in the web browser. Finally, *MOON* provides a thin,
no-install platform that can and will show that natural language code
can indeed still live in the same system with the low-level
computational speed.

TABLE OF CONTENTS

[DECLARATION [ii](#_Toc238824311)](#_Toc238824311)

[CERTIFICATION [iii](#_Toc237872641)](#_Toc237872641)

[DEDICATION [iv](#_Toc237872642)](#_Toc237872642)

[ACKNOWLEDGEMENTS [v](#_Toc237872643)](#_Toc237872643)

[ABSTRACT
[vi](#Xcf5a47e58bc1904a31485e5e79515719f7d4902)](#Xcf5a47e58bc1904a31485e5e79515719f7d4902)

[TABLE OF CONTENTS [vii](#_Toc238824316)](#_Toc238824316)

[LIST OF TABLES [xii](#_Toc238824317)](#_Toc238824317)

[LIST OF FIGURES [xii](#_Toc238824318)](#_Toc238824318)

[CHAPTER ONE: INTRODUCTION
[1](#chapter-one-introduction-1)](#chapter-one-introduction-1)

[1.1 Background of the Study
[1](#background-of-the-study)](#background-of-the-study)

[1.2 Statement of the Problem
[2](#statement-of-the-problem)](#statement-of-the-problem)

[1.3 Aim and Objectives of the Study
[3](#aim-and-objectives-of-the-study)](#aim-and-objectives-of-the-study)

[1.3.1 Aim of the Study [3](#aim-of-the-study)](#aim-of-the-study)

[1.3.2 Objectives of the Study
[3](#objectives-of-the-study)](#objectives-of-the-study)

[1.4 Significance of the Study
[4](#significance-of-the-study)](#significance-of-the-study)

[1.4.1 Pedagogical Significance: Bridging the Educational Chasm
[4](#pedagogical-significance-bridging-the-educational-chasm)](#pedagogical-significance-bridging-the-educational-chasm)

[1.4.2 Systems Programming and Compiler Design Contributions
[4](#systems-programming-and-compiler-design-contributions)](#systems-programming-and-compiler-design-contributions)

[1.4.3 Developer Tooling and Accessibility Contributions
[5](#developer-tooling-and-accessibility-contributions)](#developer-tooling-and-accessibility-contributions)

[1.5 Scope and Delimitations of the Study
[5](#scope-and-delimitations-of-the-study)](#scope-and-delimitations-of-the-study)

[1.5.1 Scope of the Study [5](#scope-of-the-study)](#scope-of-the-study)

[1.5.2 Delimitations of the Study
[5](#delimitations-of-the-study)](#delimitations-of-the-study)

[1.6 Organization of the Project
[6](#organization-of-the-project)](#organization-of-the-project)

[1.7 Definition of Terms
[7](#definition-of-terms)](#definition-of-terms)

[CHAPTER TWO: LITERATURE REVIEW
[9](#chapter-two-literature-review)](#chapter-two-literature-review)

[2.1 Introduction [9](#introduction)](#introduction)

[2.2 The Evolution of Programming Paradigms and Cognitive Syntax
[9](#the-evolution-of-programming-paradigms-and-cognitive-syntax)](#the-evolution-of-programming-paradigms-and-cognitive-syntax)

[2.2.1 From Machine Instructions to High-Level Abstractions
[9](#from-machine-instructions-to-high-level-abstractions)](#from-machine-instructions-to-high-level-abstractions)

[2.2.2 The Cognitive Dimensions of Notations and Accidental Complexity
[10](#the-cognitive-dimensions-of-notations-and-accidental-complexity)](#the-cognitive-dimensions-of-notations-and-accidental-complexity)

[2.2.3 Pseudocode as a Pedagogical Bridge in Computing Education
[11](#pseudocode-as-a-pedagogical-bridge-in-computing-education)](#pseudocode-as-a-pedagogical-bridge-in-computing-education)

[2.3 Comparative Analysis of Existing Pedagogical and Scripting
Languages
[12](#comparative-analysis-of-existing-pedagogical-and-scripting-languages)](#comparative-analysis-of-existing-pedagogical-and-scripting-languages)

[2.3.1 Python: Readability Versus Architectural Runtime Overhead
[12](#python-readability-versus-architectural-runtime-overhead)](#python-readability-versus-architectural-runtime-overhead)

[2.3.2 PUC-Rio Lua: Minimalist Architecture and Syntactic Rigidity
[12](#puc-rio-lua-minimalist-architecture-and-syntactic-rigidity)](#puc-rio-lua-minimalist-architecture-and-syntactic-rigidity)

[2.3.3 Visual Block Languages: The Scratch Dilemma and Transfer Deficits
[13](#visual-block-languages-the-scratch-dilemma-and-transfer-deficits)](#visual-block-languages-the-scratch-dilemma-and-transfer-deficits)

[2.3.4 Natural Language Languages: Inform 7 and AppleScript
[13](#natural-language-languages-inform-7-and-applescript)](#natural-language-languages-inform-7-and-applescript)

[2.3.5 Multiple Dispatch Architectures: Julia and Dylan
[13](#multiple-dispatch-architectures-julia-and-dylan)](#multiple-dispatch-architectures-julia-and-dylan)

[2.3.6 Synthesis of Existing Language Architectures
[14](#synthesis-of-existing-language-architectures)](#synthesis-of-existing-language-architectures)

[2.4 Theoretical Foundations of Language Parsing
[15](#theoretical-foundations-of-language-parsing)](#theoretical-foundations-of-language-parsing)

[2.4.1 Classical Parsing Paradigms (LL, LR) and Grammar Rigidity
[15](#classical-parsing-paradigms-ll-lr-and-grammar-rigidity)](#classical-parsing-paradigms-ll-lr-and-grammar-rigidity)

[2.4.2 Vaughn Pratt's Top-Down Operator Precedence (TDOP)
[15](#vaughn-pratts-top-down-operator-precedence-tdop)](#vaughn-pratts-top-down-operator-precedence-tdop)

[2.4.3 Deterministic Prefix Tries
[16](#deterministic-prefix-tries)](#deterministic-prefix-tries)

[2.5 Virtual Machine Execution Models and Instruction Dispatch
[17](#virtual-machine-execution-models-and-instruction-dispatch)](#virtual-machine-execution-models-and-instruction-dispatch)

[2.5.1 Stack-Based Versus Register-Based Virtual Machines
[17](#stack-based-versus-register-based-virtual-machines)](#stack-based-versus-register-based-virtual-machines)

[2.5.2 Instruction Dispatch: Switch Loops Versus Direct-Threaded Code
[17](#instruction-dispatch-switch-loops-versus-direct-threaded-code)](#instruction-dispatch-switch-loops-versus-direct-threaded-code)

[2.5.3 Branch Target Buffer (BTB) Exploitation and Pipeline Stall
Reduction
[18](#branch-target-buffer-btb-exploitation-and-pipeline-stall-reduction)](#branch-target-buffer-btb-exploitation-and-pipeline-stall-reduction)

[2.6 Dynamic Value Representation Paradigms
[18](#dynamic-value-representation-paradigms)](#dynamic-value-representation-paradigms)

[2.6.1 Traditional Tagged Unions and Memory Alignment Penalties
[18](#traditional-tagged-unions-and-memory-alignment-penalties)](#traditional-tagged-unions-and-memory-alignment-penalties)

[2.6.2 IEEE 754 Double-Precision NaN-Boxing and Pointer Tagging
[19](#ieee-754-double-precision-nan-boxing-and-pointer-tagging)](#ieee-754-double-precision-nan-boxing-and-pointer-tagging)

[2.7 Memory Management and Garbage Collection Theory
[20](#memory-management-and-garbage-collection-theory)](#memory-management-and-garbage-collection-theory)

[2.7.1 Tri-Color Marking Invariants and Heap Graphs
[20](#tri-color-marking-invariants-and-heap-graphs)](#tri-color-marking-invariants-and-heap-graphs)

[2.7.2 Call-Stack Recursion Hazards Versus Explicit Gray Worklists
[22](#call-stack-recursion-hazards-versus-explicit-gray-worklists)](#call-stack-recursion-hazards-versus-explicit-gray-worklists)

[2.8 Summary of Literature and Identified Research Gap
[23](#summary-of-literature-and-identified-research-gap)](#summary-of-literature-and-identified-research-gap)

[CHAPTER THREE: SYSTEM DESIGN AND METHODOLOGY
[24](#chapter-three-system-design-and-methodology)](#chapter-three-system-design-and-methodology)

[3.1 Introduction [24](#introduction-1)](#introduction-1)

[3.2 Methodological Framework and Design Justification
[24](#methodological-framework-and-design-justification)](#methodological-framework-and-design-justification)

[3.2.1 Design Philosophy and Architectural Objectives
[24](#design-philosophy-and-architectural-objectives)](#design-philosophy-and-architectural-objectives)

[3.2.2 Architectural Comparison of Proposed System Against Literature
Baselines
[24](#architectural-comparison-of-proposed-system-against-literature-baselines)](#architectural-comparison-of-proposed-system-against-literature-baselines)

[3.3 High-Level System Architecture
[26](#high-level-system-architecture)](#high-level-system-architecture)

[3.4 Formal Language Specification and Grammatical Syntax
[28](#formal-language-specification-and-grammatical-syntax)](#formal-language-specification-and-grammatical-syntax)

[3.4.1 Lexical Grammar and Token Taxonomy
[28](#lexical-grammar-and-token-taxonomy)](#lexical-grammar-and-token-taxonomy)

[3.4.2 Formal Context-Free EBNF Grammar
[30](#formal-context-free-ebnf-grammar)](#formal-context-free-ebnf-grammar)

[3.4.3 Natural Phrasal Subroutines and Identifier Boundary Semantics
[34](#natural-phrasal-subroutines-and-identifier-boundary-semantics)](#natural-phrasal-subroutines-and-identifier-boundary-semantics)

[3.5 Subsystem Design 1: Zero-Allocation Lexical Scanner
[35](#subsystem-design-1-zero-allocation-lexical-scanner)](#subsystem-design-1-zero-allocation-lexical-scanner)

[3.5.1 Sliding-Window Cursor Model and Token Extraction
[35](#sliding-window-cursor-model-and-token-extraction)](#sliding-window-cursor-model-and-token-extraction)

[3.5.2 Indentation-Aware Multiline Comment State Machine (##)
[38](#indentation-aware-multiline-comment-state-machine)](#indentation-aware-multiline-comment-state-machine)

[3.5.3 Context-Sensitive String Interpolation Token Balancing
[39](#context-sensitive-string-interpolation-token-balancing)](#context-sensitive-string-interpolation-token-balancing)

[3.6 Subsystem Design 2: SigTrie-Guided Pratt Parser and AST
Construction
[39](#subsystem-design-2-sigtrie-guided-pratt-parser-and-ast-construction)](#subsystem-design-2-sigtrie-guided-pratt-parser-and-ast-construction)

[3.6.1 Pratt Binding Power Table and Dispatch Rules
[39](#pratt-binding-power-table-and-dispatch-rules)](#pratt-binding-power-table-and-dispatch-rules)

[3.6.2 The Signature Trie (SigTrie) Finite State Automaton
[41](#the-signature-trie-sigtrie-finite-state-automaton)](#the-signature-trie-sigtrie-finite-state-automaton)

[3.6.3 Signature Mangling and Expression Boundary Guards
[43](#signature-mangling-and-expression-boundary-guards)](#signature-mangling-and-expression-boundary-guards)

[3.6.4 Dynamic Overload Resolution and Specificity Scoring
[43](#dynamic-overload-resolution-and-specificity-scoring)](#dynamic-overload-resolution-and-specificity-scoring)

[3.6.5 Abstract Syntax Tree (AST) Data Hierarchy
[44](#abstract-syntax-tree-ast-data-hierarchy)](#abstract-syntax-tree-ast-data-hierarchy)

[3.7 Subsystem Design 3: Bytecode Generation and AST-to-Bytecode
Compiler
[45](#subsystem-design-3-bytecode-generation-and-ast-to-bytecode-compiler)](#subsystem-design-3-bytecode-generation-and-ast-to-bytecode-compiler)

[3.7.1 Bytecode Instruction Set Architecture (ISA) Specification
[45](#bytecode-instruction-set-architecture-isa-specification)](#bytecode-instruction-set-architecture-isa-specification)

[3.7.2 Scope Management, Local Symbol Resolution, and Jump Patching
[46](#scope-management-local-symbol-resolution-and-jump-patching)](#scope-management-local-symbol-resolution-and-jump-patching)

[3.7.3 Ghost Frames and Scope Sliding in Comprehensions
[46](#ghost-frames-and-scope-sliding-in-comprehensions)](#ghost-frames-and-scope-sliding-in-comprehensions)

[3.7.4 Sticky Subject Comparison Chaining and Implicit Pronouns
[47](#sticky-subject-comparison-chaining-and-implicit-pronouns)](#sticky-subject-comparison-chaining-and-implicit-pronouns)

[3.8 Subsystem Design 4: The Direct-Threaded Virtual Machine
[47](#subsystem-design-4-the-direct-threaded-virtual-machine)](#subsystem-design-4-the-direct-threaded-virtual-machine)

[3.8.1 NaN-Boxed Value Representation and Object Memory Model
[47](#nan-boxed-value-representation-and-object-memory-model)](#nan-boxed-value-representation-and-object-memory-model)

[3.8.2 Activation Records, Call Frames, and Evaluation Stack Invariants
[48](#activation-records-call-frames-and-evaluation-stack-invariants)](#activation-records-call-frames-and-evaluation-stack-invariants)

[3.8.3 Direct-Threaded Execution Loop and Computed GOTO Tables
[49](#direct-threaded-execution-loop-and-computed-goto-tables)](#direct-threaded-execution-loop-and-computed-goto-tables)

[3.8.4 Inline Call-Site Polymorphic Caching
[50](#inline-call-site-polymorphic-caching)](#inline-call-site-polymorphic-caching)

[3.8.5 Open-Addressing Hash Tables and String Interning
[51](#open-addressing-hash-tables-and-string-interning)](#open-addressing-hash-tables-and-string-interning)

[3.9 Subsystem Design 5: The Iterative Mark-and-Sweep Garbage Collector
[52](#subsystem-design-5-the-iterative-mark-and-sweep-garbage-collector)](#subsystem-design-5-the-iterative-mark-and-sweep-garbage-collector)

[3.9.1 Root Set Identification and Compiler GC Shielding
[52](#root-set-identification-and-compiler-gc-shielding)](#root-set-identification-and-compiler-gc-shielding)

[3.9.2 Non-Recursive Gray Stack Tracing Algorithm
[52](#non-recursive-gray-stack-tracing-algorithm)](#non-recursive-gray-stack-tracing-algorithm)

[3.9.3 Intrusive Sweep Phase and Adaptive Heap Growth Heuristics
[53](#intrusive-sweep-phase-and-adaptive-heap-growth-heuristics)](#intrusive-sweep-phase-and-adaptive-heap-growth-heuristics)

[3.9.4 Binary Rope Strings and Single-Character ASCII Interning
[53](#binary-rope-strings-and-single-character-ascii-interning)](#binary-rope-strings-and-single-character-ascii-interning)

[3.10 Subsystem Design 6: Dynamic Type System and Universal Casting
[55](#subsystem-design-6-dynamic-type-system-and-universal-casting)](#subsystem-design-6-dynamic-type-system-and-universal-casting)

[3.10.1 Prototype-Free Type Blueprints and Instance Records
[55](#prototype-free-type-blueprints-and-instance-records)](#prototype-free-type-blueprints-and-instance-records)

[3.10.2 1-Based Bipolar Indexing and Step-Slicing Arithmetic
[56](#based-bipolar-indexing-and-step-slicing-arithmetic)](#based-bipolar-indexing-and-step-slicing-arithmetic)

[3.11 Subsystem Design 7: Native Standard Library Interface
[56](#subsystem-design-7-native-standard-library-interface)](#subsystem-design-7-native-standard-library-interface)

[3.11.1 Declarative Native Binding Interface
[56](#declarative-native-binding-interface)](#declarative-native-binding-interface)

[3.11.2 Core, Math, String, List, and POSIX File I/O Modules
[57](#core-math-string-list-and-posix-file-io-modules)](#core-math-string-list-and-posix-file-io-modules)

[3.12 Subsystem Design 8: Embedded Language Server Protocol (LSP) Daemon
[58](#subsystem-design-8-embedded-language-server-protocol-lsp-daemon)](#subsystem-design-8-embedded-language-server-protocol-lsp-daemon)

[3.12.1 JSON-RPC 2.0 Transport and Protocol State Machine
[58](#json-rpc-2.0-transport-and-protocol-state-machine)](#json-rpc-2.0-transport-and-protocol-state-machine)

[3.12.2 Semantic Token Legend and Incremental Document Diagnostics
[60](#semantic-token-legend-and-incremental-document-diagnostics)](#semantic-token-legend-and-incremental-document-diagnostics)

[3.12.3 Hover Docstring Extraction and Levenshtein Typo Suggestion
Oracle
[61](#hover-docstring-extraction-and-levenshtein-typo-suggestion-oracle)](#hover-docstring-extraction-and-levenshtein-typo-suggestion-oracle)

[3.13 Subsystem Design 9: WebAssembly Compilation and Interactive Web
IDE
[61](#subsystem-design-9-webassembly-compilation-and-interactive-web-ide)](#subsystem-design-9-webassembly-compilation-and-interactive-web-ide)

[3.13.1 WebAssembly Compilation and Asyncify Fiber Architecture
[61](#webassembly-compilation-and-asyncify-fiber-architecture)](#webassembly-compilation-and-asyncify-fiber-architecture)

[3.13.2 Interactive Web Playground and Algorithm Showcases
[63](#interactive-web-playground-and-algorithm-showcases)](#interactive-web-playground-and-algorithm-showcases)

[3.14 Summary of Methodology
[63](#summary-of-methodology)](#summary-of-methodology)

[CHAPTER FOUR: SYSTEM IMPLEMENTATION AND TESTING
[65](#chapter-four-system-implementation-and-testing)](#chapter-four-system-implementation-and-testing)

[4.1 System Implementation Environment and Toolchain
[65](#system-implementation-environment-and-toolchain)](#system-implementation-environment-and-toolchain)

[4.1.1 Host Hardware and Operating System Environment
[65](#host-hardware-and-operating-system-environment)](#host-hardware-and-operating-system-environment)

[4.1.2 The C99 Systems Programming Pipeline
[65](#the-c99-systems-programming-pipeline)](#the-c99-systems-programming-pipeline)

[4.1.3 Emscripten Cross-Compilation Pipeline
[66](#emscripten-cross-compilation-pipeline)](#emscripten-cross-compilation-pipeline)

[4.1.4 Codebase Modular Architecture
[67](#codebase-modular-architecture)](#codebase-modular-architecture)

[4.2 Core Subsystem Implementation Deep Dive
[68](#core-subsystem-implementation-deep-dive)](#core-subsystem-implementation-deep-dive)

[4.2.1 Scanner & Tokenizer Implementation (src/scanner.c, src/scanner.h)
[68](#scanner-tokenizer-implementation-srcscanner.c-srcscanner.h)](#scanner-tokenizer-implementation-srcscanner.c-srcscanner.h)

[4.2.2 SigTrie Prefix Automaton & Expression Guards (src/sigtrie.c,
src/sigtrie.h)
[71](#sigtrie-prefix-automaton-expression-guards-srcsigtrie.c-srcsigtrie.h)](#sigtrie-prefix-automaton-expression-guards-srcsigtrie.c-srcsigtrie.h)

[4.2.3 Pratt Parser & Tagged-Union AST Construction (src/parser.c,
src/ast.c, src/ast.h)
[74](#pratt-parser-tagged-union-ast-construction-srcparser.c-srcast.c-srcast.h)](#pratt-parser-tagged-union-ast-construction-srcparser.c-srcast.c-srcast.h)

[4.2.4 Single-Pass Bytecode Emitter & Scope Manager (src/codegen.c,
src/emitter.c)
[76](#single-pass-bytecode-emitter-scope-manager-srccodegen.c-srcemitter.c)](#single-pass-bytecode-emitter-scope-manager-srccodegen.c-srcemitter.c)

[4.2.5 Direct-Threaded Virtual Machine Core (src/vm.c, src/vm.h)
[78](#direct-threaded-virtual-machine-core-srcvm.c-srcvm.h)](#direct-threaded-virtual-machine-core-srcvm.c-srcvm.h)

[4.2.6 NaN-Boxed Value Representation & Dynamic Objects (src/value.c,
src/value.h, src/object.c)
[82](#nan-boxed-value-representation-dynamic-objects-srcvalue.c-srcvalue.h-srcobject.c)](#nan-boxed-value-representation-dynamic-objects-srcvalue.c-srcvalue.h-srcobject.c)

[4.2.7 Iterative Mark-and-Sweep Garbage Collector (src/memory.c,
src/memory.h)
[84](#iterative-mark-and-sweep-garbage-collector-srcmemory.c-srcmemory.h)](#iterative-mark-and-sweep-garbage-collector-srcmemory.c-srcmemory.h)

[4.2.8 Multiple Dispatch, Universal Casting & Subscript Indexing
(src/cast.c, src/subscript.c)
[87](#multiple-dispatch-universal-casting-subscript-indexing-srccast.c-srcsubscript.c)](#multiple-dispatch-universal-casting-subscript-indexing-srccast.c-srcsubscript.c)

[4.2.9 Standard Library & Foreign Function Interface (src/native.c,
src/native.h)
[88](#standard-library-foreign-function-interface-srcnative.c-srcnative.h)](#standard-library-foreign-function-interface-srcnative.c-srcnative.h)

[4.3 Developer Tooling and Web Ecosystem Implementation
[89](#developer-tooling-and-web-ecosystem-implementation)](#developer-tooling-and-web-ecosystem-implementation)

[4.3.1 Diagnostics Engine & Levenshtein Typo Oracle (src/lsp.c,
src/error.c)
[89](#diagnostics-engine-levenshtein-typo-oracle-srclsp.c-srcerror.c)](#diagnostics-engine-levenshtein-typo-oracle-srclsp.c-srcerror.c)

[4.3.2 Native Language Server Protocol (LSP) Daemon (src/lsp.c)
[90](#native-language-server-protocol-lsp-daemon-srclsp.c)](#native-language-server-protocol-lsp-daemon-srclsp.c)

[4.3.3 Interactive REPL CLI Engine (src/main.c)
[91](#interactive-repl-cli-engine-srcmain.c)](#interactive-repl-cli-engine-srcmain.c)

[4.3.4 WebAssembly Browser IDE Architecture (MOON-web/)
[92](#webassembly-browser-ide-architecture-moon-web)](#webassembly-browser-ide-architecture-moon-web)

[4.4 Verification, Testing Strategy, and Quality Assurance
[92](#verification-testing-strategy-and-quality-assurance)](#verification-testing-strategy-and-quality-assurance)

[4.4.1 Test Suite Organization and Verification
[93](#test-suite-organization-and-verification)](#test-suite-organization-and-verification)

[4.4.2 Automated Python Test Harness & Snippet Validators
[93](#automated-python-test-harness-snippet-validators)](#automated-python-test-harness-snippet-validators)

[4.4.3 Memory Safety and Valgrind Leak Profiling
[93](#memory-safety-and-valgrind-leak-profiling)](#memory-safety-and-valgrind-leak-profiling)

[4.5 Empirical Performance Evaluation and Benchmarking
[94](#empirical-performance-evaluation-and-benchmarking)](#empirical-performance-evaluation-and-benchmarking)

[4.5.1 Benchmark Methodology and Experimental Setup
[94](#benchmark-methodology-and-experimental-setup)](#benchmark-methodology-and-experimental-setup)

[4.5.2 Comparative Execution Benchmarks
[94](#comparative-execution-benchmarks)](#comparative-execution-benchmarks)

[4.5.3 Dynamic Memory Reclamation and Garbage Collection Metrics
[96](#dynamic-memory-reclamation-and-garbage-collection-metrics)](#dynamic-memory-reclamation-and-garbage-collection-metrics)

[4.5.4 Instruction Dispatch Latency: Direct-Threading vs. Switch-Loop
[97](#instruction-dispatch-latency-direct-threading-vs.-switch-loop)](#instruction-dispatch-latency-direct-threading-vs.-switch-loop)

[4.6 Usability and Pedagogical Ergonomics Evaluation
[97](#usability-and-pedagogical-ergonomics-evaluation)](#usability-and-pedagogical-ergonomics-evaluation)

[4.6.1 Cognitive Dimensions Evaluation
[97](#cognitive-dimensions-evaluation)](#cognitive-dimensions-evaluation)

[4.6.2 Whiteboard-to-Execution Fidelity Case Studies
[98](#whiteboard-to-execution-fidelity-case-studies)](#whiteboard-to-execution-fidelity-case-studies)

[4.6.3 Algorithmic Implementation Case Studies
[99](#algorithmic-implementation-case-studies)](#algorithmic-implementation-case-studies)

[4.7 Discussion of Results and Engineering Trade-offs
[99](#discussion-of-results-and-engineering-trade-offs)](#discussion-of-results-and-engineering-trade-offs)

[4.8 Summary of Chapter Four
[100](#summary-of-chapter-four)](#summary-of-chapter-four)

[CHAPTER FIVE: CONCLUSION
[101](#chapter-five-conclusion)](#chapter-five-conclusion)

[5.1 Summary of Findings and Objectives Achievement
[101](#summary-of-findings-and-objectives-achievement)](#summary-of-findings-and-objectives-achievement)

[5.2 Key Research and Engineering Contributions
[102](#key-research-and-engineering-contributions)](#key-research-and-engineering-contributions)

[5.2.1 Pedagogical Contribution: The Isomorphic Pseudocode Bridge
[102](#pedagogical-contribution-the-isomorphic-pseudocode-bridge)](#pedagogical-contribution-the-isomorphic-pseudocode-bridge)

[5.2.2 Systems Programming Contribution: The SigTrie Prefix DFA
[102](#systems-programming-contribution-the-sigtrie-prefix-dfa)](#systems-programming-contribution-the-sigtrie-prefix-dfa)

[5.2.3 Systems Architecture Contribution: Ultra-Lightweight
Direct-Threaded Engine
[102](#systems-architecture-contribution-ultra-lightweight-direct-threaded-engine)](#systems-architecture-contribution-ultra-lightweight-direct-threaded-engine)

[5.2.4 Developer Tooling Contribution: Zero-Dependency Embedded LSP
Server
[103](#developer-tooling-contribution-zero-dependency-embedded-lsp-server)](#developer-tooling-contribution-zero-dependency-embedded-lsp-server)

[5.3 Limitations of the Current Implementation
[103](#limitations-of-the-current-implementation)](#limitations-of-the-current-implementation)

[5.4 Recommendations for Future Research and Development
[104](#recommendations-for-future-research-and-development)](#recommendations-for-future-research-and-development)

[5.4.1 Empirical Classroom Pedagogical Trials
[104](#empirical-classroom-pedagogical-trials)](#empirical-classroom-pedagogical-trials)

[5.4.2 Just-In-Time (JIT) Compiler Backend
[104](#just-in-time-jit-compiler-backend)](#just-in-time-jit-compiler-backend)

[5.4.3 Actor-Model Concurrency and Async/Await Fibers
[104](#actor-model-concurrency-and-asyncawait-fibers)](#actor-model-concurrency-and-asyncawait-fibers)

[5.4.4 Package Management and Ecosystem Infrastructure
[104](#package-management-and-ecosystem-infrastructure)](#package-management-and-ecosystem-infrastructure)

[5.5 Final Concluding Remarks
[105](#final-concluding-remarks)](#final-concluding-remarks)

[REFERENCES [106](#references)](#references)

[APPENDIX A: COMPLETE FORMAL EBNF GRAMMAR SPECIFICATION
[110](#_Toc238824463)](#_Toc238824463)

[APPENDIX B: 61-OPCODE BYTECODE INSTRUCTION SET (ISA)
[119](#Xf9704f71d6a61f1e98484542a60a3cee52fe8c8)](#Xf9704f71d6a61f1e98484542a60a3cee52fe8c8)

[APPENDIX C: STANDARD LIBRARY FUNCTION CATALOG
[119](#X1c810cca3cb469a8add9f12a7e87e1d5232c2f2)](#X1c810cca3cb469a8add9f12a7e87e1d5232c2f2)

[APPENDIX D: COMPLETE SOURCE CODE OF ALGORITHMIC CASE STUDIES
[121](#X49522d5e4de2a70065f66930d5db2dc177470f5)](#X49522d5e4de2a70065f66930d5db2dc177470f5)

**\**

[]{#_Toc238824317 .anchor}LIST OF TABLES

[Table 1 Architectural and Ergonomic Comparison of Scripting and
Educational Languages [14](#_Toc238667467)](#_Toc238667467)

[Table 2 Memory Footprint and Access Latencies of Value Representation
Techniques [20](#_Toc238667468)](#_Toc238667468)

[Table 3 Architectural Comparison of Proposed System Against Literature
Baselines [25](#_Toc238667469)](#_Toc238667469)

[Table 4 Complete Token Taxonomy and Classification
[28](#_Toc238667470)](#_Toc238667470)

[Table 5 Pratt Operator Precedence Binding Power Hierarchy
[40](#_Toc238667471)](#_Toc238667471)

[Table 6 Multiple Dispatch Type Specificity Scoring Matrix
[44](#_Toc238667472)](#_Toc238667472)

[Table 7 Universal Type Casting (as) Conversion Matrix
[56](#_Toc238667473)](#_Toc238667473)

[Table 8 Semantic Token Legend Classification for LSP Engine
[60](#_Toc238667474)](#_Toc238667474)

[Table 9 Source Codebase Physical Architecture and Module Breakdown
[67](#_Toc238667475)](#_Toc238667475)

[Table 10 Empirical Benchmark Execution Times (ms) and Peak Resident
Memory (MB) [95](#_Toc238667476)](#_Toc238667476)

[Table 11 Dynamic Memory Reclamation and Garbage Collection Metrics
[96](#_Toc238667477)](#_Toc238667477)

[Table 12 Instruction Dispatch Latency Comparison (Fibonacci 32
Benchmark) [97](#_Toc238667478)](#_Toc238667478)

[]{#_Toc238824318 .anchor}LIST OF FIGURES

[Figure 1 Tri-Color Garbage Collection Invariants in Dynamic Heaps
[21](#_Toc238667523)](#_Toc238667523)

[Figure 2 Complete 6-Stage Compiler and Virtual Machine Execution
Pipeline [27](#_Toc238667524)](#_Toc238667524)

[Figure 3 Lexical Scanner Finite State Machine (FSM) Transition Diagram
[37](#_Toc238667525)](#_Toc238667525)

[Figure 4 SigTrie Deterministic Automaton for Multi-Word Phrasal
Signatures [42](#_Toc238667526)](#_Toc238667526)

[Figure 5 64-Bit IEEE 754 NaN-Boxing Memory Encoding Scheme
[48](#_Toc238667527)](#_Toc238667527)

[Figure 6 Instruction Dispatch Comparison: Switch-Case vs
Direct-Threaded Computed GOTO [50](#_Toc238667528)](#_Toc238667528)

[Figure 7 Iterative Gray Stack Mark-and-Sweep Worklist Traversal
[54](#_Toc238667529)](#_Toc238667529)

[Figure 8 Language Server Protocol (LSP) JSON-RPC Request-Response
Lifecycle [59](#_Toc238667530)](#_Toc238667530)

[Figure 9 WebAssembly Browser IDE Pipeline Architecture
[62](#_Toc238667531)](#_Toc238667531)

[Figure 10 Mean Execution Time on Heavy Allocation & Numerical Loops
(Lower is Better) [95](#_Toc238667532)](#_Toc238667532)

# CHAPTER ONE: INTRODUCTION {#chapter-one-introduction-1}

## Background of the Study

The core of computer science education and software engineering is
computational thinking and algorithmic problem-solving (Wing, 2006).
Often times, the first course in computational problem-solving taught in
academic institutions around the world is based on the use of
*pseudocode*, an informal and high-level description of an algorithm
that is expressed using the structural conventions of programming
languages, but without the machine-specific syntactic details, memory
management requirements, and language-specific boilerplate (Cormen et
al., 2022).

*Pseudocode*, by being very close in syntax to the way people think, is
an essential pedagogical tool to serve as a bridge between the way we
reason and the way that programs are written. As instructors and
students formulate algorithms on paper or a whiteboard, they tend to
speak clearly, in descriptive algorithmic terms (*for each item on a
list*, *set score to score + 10*, *if key is in map*). Moreover, it is
intuitive to formal discourse and human counting that they use 1-based
indexing, with the first element of a sequence being position 1.
*Pseudocode* helps students focus their cognitive effort on the abstract
concepts of an algorithm: how the algorithm changes state, how to write
loop invariants, how to divide and conquer, and asymptotic time
complexity (Brooks, 1987).

But a core pedagogical problem is that students move from whiteboard
*pseudocode* to a real software development environment and then have to
implement. In the traditional introductory computer science courses,
students are expected to code their conceptual computer science
algorithms into an industry programming language like C, C++, Java, or
Python. This translation process introduces an extreme level of what
Brooks calls '*syntactic accidental complexity'* (Brooks, 1987;
Luxton-Reilly et al., 2018). Opaque compiler diagnostics due to minor
punctuation errors, confusing 0-based offset arithmetic and rigid
boilerplate requirements are common issues that students face. As a
result, significant teaching hours and cognitive effort are lost on
addressing simple syntax issues and problems.

These barriers have been the subject of educational research, which has
yielded two conflicting paradigms with their own set of limitations:

1.  *Visual Block Based Environments* (e.g., Scratch, Blockly): These
    environments remove the need for students to write code entirely,
    but when students move to a text-based software engineering
    environment, they are challenged with a very strong transfer deficit
    (Weintrop & Wilensky, 2017).

2.  *Industrial Scripting Languages*, such as Python or Lua, are less
    difficult to learn than compiled systems languages, but still retain
    syntax borrowed from history that can cause cognitive impedance
    mismatches for newer programmers; for example, LUA and Python use
    0-based indexing, and they have rigid and strict prefix-only
    notation for functions.

The general design problem in programming language engineering is how to
balance the following two extremes: how to achieve the intuitive and
natural expressiveness of whiteboard *pseudocode* and the rigorous
formal semantics, deterministic compilation, low overhead of memory
usage and high throughput that a modern-day programming language
requires.

The *MOON* Programming Language is developed and designed to overcome
this basic challenge. *MOON* is a dynamically typed, high-performance,
open-source programming language with a direct-threaded bytecode virtual
machine from first principles designed in ANSI C99. An easy-to-use and
human-centric syntax, together with cutting edge compiler and virtual
machine engineering techniques, make *MOON* an authentic and fast
executing *pseudocode* environment for computer science education and
lightweight systems scripting.

## Statement of the Problem

There are some major issues in computer science pedagogy and the
engineering of programming languages. Below are some of them:

*The Accidental Complexity and Syntactic Fragility Barrier*

Common introductory computer science courses often experience high
dropout and failure rates, including a disproportionately high number of
students who have a difficult time learning the traditional syntax of
the programming languages used in CS classes (Luxton-Reilly et al.,
2018; Stefik & Siebert, 2013). The barrier is not only visual, but also
due to \"dense syntactic noise\" and \"overloaded symbolic operators.
For instance, the traditional C-family languages make some of their
operators work in non-intuitive ways, a popular one especially confusing
assignment ( = ) with equality comparison ( == ). This particular
semantic ambiguity can lead to logic errors; ones that tend to trip
absolute beginners who are just starting out, as well as seasoned
programmers working in larger code bases with complex code.

In addition, token delimiters, nested parentheses and offsets from
($0 \leq i\text{<}N$) are all things that students are still expected to
learn and remember. When these arbitrary rules are broken, the compiler
generates cryptic error messages, which presuppose the knowledge of the
architecture and tend to make students feel out of place and lost, as
well as the experienced developers. As a result, Off-by-one errors
($OBOE$) and silent equality assignments are still common causes of
logic bugs, forcing mental resources to be devoted to them instead of
actual computer science concepts to be learned.

*The Educational Tooling and Transfer Deficit*

The pedagogical interventions being used do not ensure a continuity
between algorithmic conceptualization and production engineering.
Although the visual block-based approaches to program construction
(e.g., Scratch) are effective for introducing basic procedural flow to
younger learners, empirical research shows that students have serious
cognitive challenges in moving from visual block-based programming to
text-based coding (Weintrop & Wilensky, 2017). Students have difficulty
navigating the keyboard, editing a text file, managing the file system
and debugging terminal output. In contrast, text-based languages often
don\'t have the modern developer tools that are available in languages
like Java, such as real-time language server diagnostics, or
zero-install browser playgrounds, which are incredibly difficult to set
up in a first-year classroom.

*The Performance-Readability Dichotomy in Language Runtimes*

Traditionally, domain-specific languages and natural-language
programming languages (like AppleScript, HyperTalk and Inform 7) have
emphasized the readability of their syntax over the execution
performance and determinism of the systems they are developed for. They
typically had ambiguous grammars, slow non-deterministic parsing that
involved backtracking $O(N^{2})$ or exponential time) or used an
inefficient Abstract Syntax Tree (AST) tree-walking compiler interpreter
that led to excessive memory allocations and very high CPU cache misses
(Nystrom, 2021). This has led to the educational and naturalistic
languages to be seen as inefficient toys, not appropriate for heavy
computing.

There is a need for a language system that brings together human-centric
expressiveness and systems level performance: it is an urgent research
and engineering challenge to design and construct an actual text-based
programming language that parses natural language statements
deterministically in linear time, runs on a direct-threaded virtual
machine with minimal memory footprint, has built-in tooling for
developers and can be compiled into WebAssembly with seamless browser
access.

## Aim and Objectives of the Study

### Aim of the Study

The main aim of this research project is to create *MOON*, a
high-performance dynamically-typed programming language and a dynamic
execution engine (in the form of bytecode) that is designed to combine
human friendly natural *pseudocode* syntax with deterministic
compilation, low-overhead memory management and modern developer tools.

### Objectives of the Study

To accomplish this aim, a series of research, design and engineering
objectives are set for the project:

1.  ***Grammar & Language Design***: To build a formal lexical and
    syntactic grammar that can be used to implement features like
    multi-word natural phrasal subroutines, human-centric 1-based
    indexing, string interpolation, chained comparison expressions, etc.

2.  ***Compiler Frontend Architecture***: To build an efficient compiler
    frontend that parses and converts the source code into an Abstract
    Syntax Tree (AST) using Top-Down Operator Precedence (Pratt parsing)
    with an efficient Deterministic Signature Trie (SigTrie) for fast
    and deterministic phrasal signature disambiguation.

3.  ***Bytecode ISA & Virtual Machine Engine***: To build a compact
    bytecode Instruction Set Architecture (ISA) and a high throughput
    stack-based Virtual Machine based on direct-threaded instruction
    dispatch (computed gotos).

4.  ***Memory Model & Garbage Collection***: To design a 64-bit IEEE 754
    NaN-boxed value representation and an iterative, non-recursive mark
    and sweep garbage collector that uses an explicit worklist gray
    stack for cyclic heap traversals to avoid call-stacks exceeding the
    stack size limit.

5.  ***Dynamic Type System & Multiple Dispatch***: To implement a
    dynamic type system that has prototype-free blueprints, multiple
    dispatch polymorphism with runtime specificity scoring and
    structured dictionary-to-blueprint runtime data hydration.

6.  ***Developer Tooling & Web Integration***: To create an embedded
    Emscripten-compiled WebAssembly execution engine in a Web browser
    with an interactive Web playground, a contextual terminal error
    engine with Levenshtein-distance typo suggestions, and an embedded
    JSON-RPC 2.0 Language Server Protocol (LSP) daemon for native IDE
    integration.

7.  ***System Verification & Evaluation***: Valgrind memory leak
    profiling, empirical dimension benchmark comparison with industry
    interpreters (CPython 3.13, PUC-Rio Lua 5.1, Node.js V8), and
    cognitive dimension case studies, plus comprehensive unit test
    suites, are used to rigorously evaluate the correctness, memory
    safety, execution throughput, and cognitive expressiveness of the
    language, respectively.

## Significance of the Study

The project provides tangible results in computer science education,
software engineering and programming language systems design.

### Pedagogical Significance: Bridging the Educational Chasm

*MOON* is a *pseudocode* environment that allows computer scientists and
students to write and run *pseudocode*. *MOON* supports the programmer
to write code without any arbitrary syntactic friction, such as
semicolons, required type annotations, 0-based index translation, etc.,
and also preserves structured programming invariants, thereby making it
easy for novice programmers to translate whiteboard algorithms into
working code. Unlike the visual block language, *MOON* is a true
text-based programming language that can serve as a smooth bridge from
other languages to industry-standard languages like C, Python and Java,
without leading to a transfer deficit.

### Systems Programming and Compiler Design Contributions

The research at the systems level demonstrates that a programming
language can be naturally phrased, yet still have a fast and
deterministic parsing and execution. This project is an implementation
of a combination of Vaughn Pratt\'s Top-Down Operator Precedence and a
Signature Prefix Trie (SigTrie DFA) to show that arbitrary multi-word
sentences such as *calculate (x) plus (y) divided by (z)* can be parsed
and dispatched in deterministic time. In addition, with 64-bit IEEE 754
NaN-boxing and direct-threaded computed goto dispatching in pure ANSI
C99 language, *MOON* is as efficient as more mature scripting languages
such as Lua and Python in terms of execution speed and memory usage.

### Developer Tooling and Accessibility Contributions

The programmer experience needs to be a first-class citizen for modern
programming language design. *MOON* embeds an embedded JSON-RPC 2.0
Language Server Protocol daemon into the C99 binary, paving the way for
real-time diagnostics, semantic highlighting and hover documentation to
standard code editors (like Visual Studio Code and NeoVim) without any
external language server runtimes. Also, as the entire engine is now
packaged as one single WebAssembly unit, it is now accessible to
everyone, allowing it to be executed in regular web browsers in the
classroom.

## Scope and Delimitations of the Study

### Scope of the Study

This project focuses on the entire design, implementation and evaluation
of the *MOON* programming language system:

- Language Specification: The formal lexical rules, context-free EBNF
  grammar, 1-based indexing semantics, multi-word phrasal subroutines,
  blueprint object modeling, and operator precedence binding tables.

- Compiler Frontend: A zero-allocation lexical scanner, an indentation
  aware comment processor (# and ##), a Pratt parser, a Signature Trie
  (SigTrie) deterministic automaton, AST memory management, symbol table
  scoping and a single pass bytecode code generator.

- Virtual Machine Backend: It features a 61-opcode RISC-like instruction
  set architecture, direct-threading virtual machine of computed-goto,
  64-bit IEEE 754 NaN-boxed value, dynamic call frames, open-addressing
  hash tables for function symbols with FNV-1a hashing, binary string
  ropes, and an iterative mark and sweep garbage collector.

- Standard Library: Basic math, string, list manipulations, file
  input/output modules in native C-language.

- Tooling Ecosystem: A full-fledged Web IDE running WebAssembly via
  Emscripten, a JSON-RPC 2.0 Language Server Protocol server, an
  interactive REPL with visual depth indicators and empathetic terminal
  diagnostics with Levenshtein-distance typo correction.

- Evaluation Framework: Automated unit test validation based on 19
  categories and 59 test suites, empirical benchmark testing against
  CPython 3.13, Lua 5.1 and Node.js v24, and cognitive dimension
  expressiveness analyses using Valgrind memory leak checks.

### Delimitations of the Study

In order to maintain focus with a rigorous systems-level verification
within the constraints of an undergraduate research project, the
following delimitations are set:

- Single-Threaded Concurrency Model: *MOON* virtual machine is a
  single-threaded model of processes execution. The multi-core
  parallelism and primitive tools for thread synchronization are not
  discussed here and will be explored in the future. Also, the
  asynchronous actor models are not considered here and will be
  addressed in the future.

- Absence of Just-In-Time (JIT) Machine Code Generation: It is a
  directly threaded bytecode interpreter. It does not convert the
  bytecode to native machine code of x86_64 or ARM through JIT compilers
  at runtime (like DynASM or LLVM).

- Numeric Representation: *MOON* numbers are all 64-bit IEEE 754 double
  (32-bit IEEE 754 double with 32-bit integer exponent) to match the
  IEEE 754 double precision standard that\'s used by JavaScript and Lua
  5.2, with an exact precision of 53 bits. There are no
  arbitrary-precision big integers and native complex numbers.

- POSIX and Browser Platform Targets: The native CLI engine is designed
  to run on normal POSIX-compliant operating systems (such as Linux or
  macOS), as well as the WebAssembly (WASM) browser runtime. Not all of
  the Windows win32 API is directly supported.

- Standard Library Scope: *MOON* provides a library of basic algorithms
  and supporting software to help develop a basic algorithmic
  problem-solving paradigm, such as how to read and write to files, how
  to interact with the console, how to perform math operations, how to
  manipulate sequences and more; writing an extensive, enterprise-ready
  standard library is beyond the scope of this work. There are many
  other advanced topics like network socket programming, cryptographic
  hashing suites, and graphical user interface (GUI) bindings that are
  skipped and will be part of the future ecosystem expansion.

## Organization of the Project

This project is structured into five cohesive chapters, accompanied by a
comprehensive technical appendix:

*Chapter One: Introduction* sets the context for the study, states the
problem of syntactic *accidental complexity*, explains the aim and the
seven objectives, clarifies the research importance and explains the
scope and delimitations.

*Chapter Two: Literature Review* carries out a thorough study of
paradigms, cognitive dimensions of notations, classical parsing theory
vs. Pratt parsing theory, VM instruction dispatching (switch vs. direct
threading), dynamic value representations (tagged unions vs.
NaN-boxing), and garbage collection theory, programming language
paradigms. Analyses the current baseline languages (Python, Lua, Julia,
Inform 7, Smalltalk, and Scratch) to identify the main problem in the
literature.

*Chapter Three: System Design and Methodology* outlines the conceptual
design and formal methodology of the *MOON* system, including the
architectural comparison matrix which supports the design choices, the
formal EBNF grammar, the zero-allocation scanner FSM, the SigTrie
phrasal matching algorithm, the 61-opcode ISA, the direct-threaded VM
architecture, the NaN-boxing bit allocations, the iterative
mark-and-sweep GC, the LSP daemon, and the WebAssembly pipeline.

*Chapter Four: System Implementation and Testing* analyzes ANSI C99
physical implementation (src/\*.c, src/\*.h) in more detail. Outlines
the framework for documents (59 test suites, 623 test cases, automated
snippet validators, Valgrind memory safety audits), empirical
performance comparisons to CPython 3.13, Lua 5.1, and Node.js v24, and
cognitive dimension case studies.

*Chapter Five: Conclusion* compounds the project results with respect to
the seven research goals, identifies important academic and systems
results, discusses existing complications in implementation, and offers
practical suggestions for academic adoption and future research (JIT
compilation, concurrency, self-hosting).

*References & Appendices* includes full APA 7th Edition citations, full
formal EBNF grammar specification (Appendix A), 61-opcode bytecode ISA
reference (Appendix B), standard library function catalog (Appendix C),
and all the source code for algorithmic case studies (Appendix D).

## Definition of Terms

The following are formally defined concepts used in technical writing
and academic writing that help to ensure that technical precision and
academic writing are communicated clearly and unambiguously.

*Abstract Syntax Tree* (AST): A tree-like intermediate representation of
source code with child nodes containing operands, and interior nodes
containing operators, which is independent of superficial syntax items
like parentheses, curly braces and colons (Aho et al., 2006).

*Activation Record* (Call Frame): A region of execution memory on the VM
call stack that maintains the context of the execution of a function
call (including its instruction pointer, base stack slot pointer, local
variable bindings etc.).

*Branch Target Buffer* (BTB): A specialized hardware cache within modern
CPU used to predict the instruction target of indirect branches and
jumps to avoid stalls in the CPU instruction pipeline (Hennessy &
Patterson, 2017).

*Bytecode*: A small and platform independent intermediate instruction
set that can be efficiently executed by a virtual machine interpreter,
that is, by software instead of hardware.

*Computed GOTO* (Direct-Threaded Code): An optimized virtual machine
instruction dispatch technique (GCC and Clang support: labels-as-values
extension &&label) in which every opcode contains the address of the
handler in which it is executed, instead of a central switch jump table,
and also optimizes CPU BTB prediction (Ertl & Gregg, 2003).

*Dynamic Typing*: A programming language type system model in which type
checking is done dynamically at runtime during the execution of the
program and in which types of variables are not checked at compile-time,
so that variables can change type over their lifetime.

*Inline Caching*: A runtime optimization technique that stores the
result of an expensive method look up or property offset at the bytecode
site of its call, to make subsequent polymorphic invocations (Deutsch &
Schiffman, 1984) faster.

*Iterative Mark-and-Sweep Garbage Collection*: A 2-phase dynamic memory
reclamation algorithm that accurately determines whether an allocation
is live by walking through active root pointers and sweeping unreachable
allocations. The iterative variant uses an explicit worklist stack to
prevent the C call stack from growing too deep when traversing a deep
object graph (Jones et al., 2012).

*Language Server Protocol* (LSP): A specification created by Microsoft
that uses JSON-RPC 2.0 to enable communication between programming
language analysis tools (compilers, interpreters) and developer code
editors to implement consistent autofill, diagnostics and hover
documentation (Microsoft, 2024).

*Multiple Dispatch* (Multimethod): A polymorphic dispatch mechanism in
which the implementation of a chosen function or method is selected at
runtime depending on the types of objects passed to the call, not just
the single object which was the receiver of the call (Bobrow et al.,
1986).

*NaN-Boxing* (NaN-Tagging): A value-dense representation scheme for IEEE
754 double precision floating-point Not-a-Number (NaN) values which use
the redundant bit pattern in a double precision floating-point number to
represent pointers, Booleans and immediate values without heap
indirection, while preserving other uses of IEEE 754 double precision
floating-point number bit patterns (Nystrom, 2021).

*Phrasal Signature*: A multi-word variable or subroutine identifier in
*MOON* containing both literal identifier tokens and/or positional
argument slots, e.g., `max of ( a ) and ( b )`, allowing to call
functions naturally, like in a sentence.

*Rope*: A binary tree data structure for efficient string
representation, string concatenations are done in $O(1)$ time, by
pointing a new node instead of creating a new string and copying
contiguous characters in memory (Boehm et al., 1995).

*Signature Trie* (SigTrie): A *MOON* compiler-specific implementation of
a special deterministic prefix tree data structure used to index
multi-word subroutines that allows the parser to resolve multi-token
function calls in deterministic time $O(K)$ where is the number of
tokens in the multi-word function call.

*Top-Down Operator Precedence* (Pratt Parsing): A technique for parsing
developed by Vaughn Pratt (1973), which attaches the semantic functions
of tokens and numeric binding powers, and resolves complex operator
precedence and infix associativity using a recursive, non-backtracking
algorithm.

*WebAssembly* (WASM): A virtual machine with a binary instruction format
and designed to be an ambitious portable, high-performance compilation
target that can be used to execute native code at near-native speed
(Haas et al., 2017) in modern web browsers.

# CHAPTER TWO: LITERATURE REVIEW

## Introduction

Programming language design is a special area of computer science at the
cross-road of human cognitive psychology, formal language theory and
computer systems engineering. The design of a programming language
affects the way that software engineers will specify their computational
problem-solving logic, as well as the efficiency with which the
underlying hardware will interpret the language expressions.

This chapter summarizes thoroughly the theory, evolution and
state-of-the-art engineering techniques for modern programming language
runtimes and pedagogical systems. We explore the evolution of the
paradigm of programming and the cognitive effect of the syntactic
notation over novice learners in Section 2.2. The comparative analysis
of the languages found in the real world, that is, the languages of
scripting and education, is discussed in Section 2.3, and the result of
this discussion is a matrix of the trade-offs between these languages.
In section 2.4, parsing paradigms are examined and compared with the
classical grammar-based parsers with the Top-Down Operator Precedence
and deterministic prefix tries proposed by Vaughn Pratt. Section 2.5
discusses virtual machine architectures and instruction dispatching
methods, focusing on direct-threaded computed-goto execution and Branch
Target Buffer (BTB) optimization. Section 2.6 discusses dynamic value
representations in comparison to NaN-boxing using IEEE 754 double
precision. In section 2.7, we examine dynamic memory management, which
includes tri-color marking invariants and preventing call-stack
recursion overflow by using explicit worklists. Finally, Section 2.8
synthesizes the literature to identify the specific research and
engineering gap addressed by this study.

## The Evolution of Programming Paradigms and Cognitive Syntax

### From Machine Instructions to High-Level Abstractions

The evolution of programming languages has always been guided by a
desire to achieve greater levels of expressive abstraction (Wegner,
1976). Programmers of first-generation languages (pure machine code)
wrote programs in binary words representing the operation codes of the
processor. With second generation assembly languages, symbolic mnemonics
(MOV, ADD, JMP, etc.) were added, but the languages remained isomorphic
to particular CPU instruction set architectures (ISAs).

In the later part of the 1950s, third generation languages (3GLs) were
developed, such as Backus\'s FORTRAN (1957) and the international ALGOL
60 (Naur, 1960) that integrated algebraic expressions and structured
block hierarchies that were machine independent. ALGOL 60 introduced
important ideas of modern language syntax like nested lexical scopes,
compound statements and recursive function definitions via Backus-Naur
Form (BNF). Other milestones followed, including C (1972) by Dennis
Ritchie which had structured control flow and direct access to memory
addresses, the language that is the underlying basis for most modern
operating systems and runtime environments.

In the late 1980s and 1990s, new dynamically typed, interpreted and
object-oriented scripting languages emerged, such as Smalltalk-80
(Goldberg & Robson, 1983), Perl (Wall, 1987), Python (van Rossum, 1995),
Ruby (Matsumoto, 1995), and JavaScript (Eich, 1995). These languages\'
emphasis was on the speed of application development, with automatic
garbage collection, dynamic typing, rich associative mappings
(dictionaries), and flexible runtime meta-programming.

Despite all this progress, even the current syntax of industrial
languages is very much rooted in the past, that is, in the conventions
of ALGOL and C. The conventions---symbolic punctuation delimiters (i.e.
\";\" to mark the end of a statement, \"{\" to begin a block, and \")\"
to end a function call, rather than \"begin\", or \"end\"---rigid prefix
operator notations (i.e. \"x++\", but no \"++x\", mandatory function
call parentheses barriers (x++ or ++x, but no x), and 0-based offset
indexing (rather than 1-based or other), were designed to simplify the
implementation of a compiler that could be implemented in a single pass
on hardware that was limited in memory (Scott, 2015).

### The Cognitive Dimensions of Notations and Accidental Complexity

The *Cognitive Dimensions of Notations* (CDN) framework was proposed by
Green and Petre (1996) as a way to assess the psychological and
educational usability of programming notations. CDN offers a structured
language of cognitive aspects that can assess the impact that design
decisions in an information artefact have on the cognitive load of the
user.

The following are some of the cognitive dimensions that shed light on
why the current syntax of programming languages can be very challenging
to learners:

1.  *Diffuseness / Terseness*: The length/brevity of a notation is
    measured in this dimension. Very diffuse languages need a lot of
    boilerplate for simple operations and very compact languages use
    very cryptic combinations of symbols that obscure the meaning.

2.  *Error-Proneness*: How predictable, accidental slips are made by the
    syntax of the notation. Traditional C-style languages use short
    symbolic operators that are more optimized for the expert user for
    expert keystroke reduction, but make it harder for other users to
    think. The visual similarity of the assignment operator ( = ) and
    the equality operator ( == ) is one of the best examples, and a
    common source of confusion for advanced programmers when refactoring
    code.

3.  *Closeness of Mapping*: The similarity of the user\'s mental model
    of the problem domain and the notations provided by the programming
    language. A human solving an algorithmic problem thinks in natural
    language (for each item in the collection). The mapping becomes
    closer but when this conceptualization needs to be translated into
    iterations of indexes by the programmer, making sure the length from
    the container, then the closeness of the mapping diminishes
    significantly.

4.  *Viscosity*: The opposition of a system to change within a local
    area. Languages that are sensitive to the position of typing or the
    structure of the formatting are highly viscous, and their prototypes
    are hard to create and improve.

Theory in software engineering has laid the foundation for useful
distinctions in software complexity, including *essential complexity*
and *accidental complexity*. In software engineering theory, Brooks
(1987) made the seminal distinction between essential complexity and
*accidental complexity*:

- *Essential complexity* is inherent in the problem itself (e.g., the
  algorithmic steps required to compute a minimum spanning tree on a
  graph).

- *Accidental complexity* is all the complexity that arises from the
  tooling, environment, syntactic representation (e.g., handling memory
  pointers, deciphering cryptic tooling messages and unhelpful compiler
  diagnostics, satisfying the static type checker for simply written
  scripts, or remembering zero offset array indexing).

The traditional industrial languages give beginners a lot of *accidental
complexity* to deal with when they learn to program their first time,
resulting in a very high learning curve that can often turn potential
computer scientists off computing (Spohrer & Soloway, 1986).

### Pseudocode as a Pedagogical Bridge in Computing Education

In order to reduce the *accidental complexity* of the syntax,
*pseudocode* is used in all computer science curricula as the main
pedagogical tool to teach algorithmic problem solving (Cormen et al.,
2022). Both *pseudocode* and natural language verbs, arithmetic symbols
and control flow with indentation remove the machine-specific syntax in
favor of natural language syntax.

*Pseudocode* has some cognitive properties which make it pedagogically
effective:

1.  Natural-Language Phrasing: *Pseudocode* has descriptive multi-word
    statements (e.g., split string by delimiter, set score to score +
    10, for each element in list), which enables the reader to
    understand the semantics without having to translate it in his or
    her head.

2.  1-Based Indexing: In a normal human conversation, the first time
    someone mentions a number, it is preceded by the term 1st. Human
    cognition and natural discourse also begin at 1 (1st is the first
    element, 2nd is the second element in the list). Because of this,
    *pseudocode* consistently uses 1-based indexing, and avoids the
    widely-used off-by-one errors (Dijkstra, 1982) that occur when using
    0 based offset calculations. That is why the computational languages
    that are widely respected for human intuition like Lua, Julia,
    MATLAB and R have been able to pioneer and maintain 1-based indexing
    in production environments.

3.  Absence of Punctuation Noise: *Pseudocode* eliminates the use of
    semicolons, curly braces, and unnecessary parentheses for greater
    readability and less clutter.

But the main limitation of *pseudocode* is that it is unable to be used
to write actual code, that is, that it is non-executable. Traditional
*pseudocode* does not have a formal context-free grammar, and no
execution engine to run, test or debug it on a computer. Therefore,
students are required to go back to the *accidental complexity* that
*pseudocode* was supposed to eliminate, the translation into strict
programming languages. Students have to go through the painful process
of translating from the whiteboard *pseudocode* to the strict
programming languages, back to the *accidental complexity* that
*pseudocode* was supposed to remove.

## Comparative Analysis of Existing Pedagogical and Scripting Languages

This section will explore six different language ecosystems, ranging
from industrial scripting to educational sandboxes, natural-language
programming and multiple dispatch architectures, to position modern
language design in the context of computer science.

### Python: Readability Versus Architectural Runtime Overhead

Today, Python (van Rossum, 1995) is the most popular introductory
computer science course programming language. Indentation-based block
scoping (the off-side rule) replaces the C-style braces and Python
offers simple, high-level dynamic collections abstractions (lists,
tuples, dictionaries).

Although Python is widely used, it has some pedagogical and low overhead
limitations for use in systems contexts:

- 0-Based Indexing Invariance: Python enforces strict 0-based indexing
  ($0 \leq i\text{<len}(list)$), preserving the traditional off-by-one
  impedance mismatch for beginners.

- Rigid Prefix Method Call Syntax: Method calls must adhere to strict
  receiver-first notation (`object.method(arg1, arg2)`), preventing the
  creation of natural, multi-word phrasal sentences.

- Heavyweight Memory and Runtime Footprint: In the standard reference
  implementation of CPython, primitive values are stored inside PyObject
  structures, which are allocated from the heap (which adds 28 bytes to
  the memory impact of a simple integer); this places high pressure on
  memory and cache-miss cost. Additionally, CPython employs a classic
  switch-based \"dispatch loop\" for bytecodes, and has a high number of
  branch mispredictions (Nystrom, 2021).

### PUC-Rio Lua: Minimalist Architecture and Syntactic Rigidity

Lua (Ierusalimschy et al., 1996) is an ultra-lightweight embeddable
scripting language, well known for its compiling in elegant ANSI C and
its high performance as well as binary footprint (\< 300 KB).

Lua introduces several design decisions that align closely with human
intuition:

- 1-Based Array Indexing: Lua tables index sequences starting from 1 by
  default, matching conventional human counting.

- Register-Based Virtual Machine: Starting with Lua 5.0, Lua pioneered
  register-based bytecode execution for dynamically typed languages,
  reducing total instruction dispatch count (Ierusalimschy et al.,
  2005).

Lua\'s syntax, however, is still very procedural and succinct. Uses
explicit keywords (function, then, do, end) and the traditional prefix
function calls *fn(a, b)*. Multi-word phrasal subroutines, object
blueprints with strict property validation, multiple dispatch
polymorphism and modern protocols for developer tools are missing from
the core language of Lua.

### Visual Block Languages: The Scratch Dilemma and Transfer Deficits

To get rid of syntax errors altogether, visual block-based programming
environments like Scratch (Resnick et al., 2009) and Blockly (Fraser,
2013) take the form of puzzle pieces that are used to assemble
programming.

While block languages excel at engaging young learners and teaching
basic control flow, empirical studies in computing education demonstrate
that there are serious transfer problems from block programming to
textual programming (Weintrop & Wilensky, 2017):

- Keyboard Velocity and Workflow Shock: Student used to drag and
  dropping with a mouse, and find keyboard navigation, file systems,
  formatting text, and using commands in command line environments
  difficult.

- Illusion of Syntax Immunity: Block language mask the reality of syntax
  rules and does not give students a way to learn how to traverse and
  understand formal grammar.

- Scalability Bottlenecks: When the problem grows to become large and
  complex, the large, unwieldy algorithms become impossible to organize
  in graphical block canvases.

### Natural Language Languages: Inform 7 and AppleScript

The idea of natural English programming has a long tradition, such as
AppleScript (Cook, 1993) and Inform 7 (Nelson, 2006).

- The *AppleScript* was a new feature for macOS, that enabled automation
  with a natural-like syntax (e.g., tell application \"Finder\" to open
  folder \"Docs\"). The grammar of AppleScript, however, was
  structurally ambiguous, with minute differences in sentence structure
  resulting in unanticipated parsing errors, and AppleScript was known
  as being *"easier to read than to write"* (Cook, 1993).

- *Inform 7* is an important step in natural-language domain-specific
  languages (DSLs), which was a program that took natural English prose
  and outputs bytecode for an interactive fiction structure, using
  advanced deductive logic and natural language processing (NLP)
  heuristics.

Inform 7\'s compilation is, however, a very costly process, and does not
employ a standard single-pass parsing system but instead uses a
pattern-matching mechanism based on rules, and is specifically designed
for interactive text simulations and not for algorithmic computation in
general.

### Multiple Dispatch Architectures: Julia and Dylan

Most object-oriented languages (like Java, C++ and Python) use *single
dispatch*, where the method that is called is determined by the runtime
type of the receiver object (*receiver.method(arg)*). Other languages,
like Dylan (Shalit, 1996) and Julia (Bezanson et al., 2017), offer
multiple dispatch (multimethod), where the method to invoke at runtime
is determined by the type of each of its arguments.

Multiple dispatch has great benefits for programming:

- It removes the odd asymmetric method hierarchies (e.g., deciding which
  class to put *matrix.multiply(vector)* into: *Matrix* or *Vector*).

- It enables to write natural polymorphic computational algorithms and
  to use natural operator overloading without having to write a lot of
  conditional type-switching logic (*if type(x) == \...*).

But Julia is dynamically compiled to native machine code using LLVM,
which means it takes a long time to execute the first plot (called
time-to-first-plot), and it is too dependent on runtime to be used in
lightweight classroom scripts or to be zero installed in browsers.

### Synthesis of Existing Language Architectures

Table 1 shows the architectural, semantic and ergonomic differences
between the main reference languages that were taken under consideration
in the literature.

+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Feature/Metric | Python 3.12      | PUC Lua 5.4 | Julia 1.10    | Inform 7    | Smalltalk-80 | Scratch 3.0   |
+================+:================:+:===========:+:=============:+:===========:+:============:+:=============:+
| Primary Focus  | General          | Lightweight | Scientific/   | Interactive | Pure Object  | Early K-12    |
| & Domain       | Scripting        | Embedding   |               | Fiction DSL | Computing    | Visual Intro  |
|                |                  |             | Numerical     |             |              |               |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Syntax Style   | Indented/Keyword | Procedural  | Algorithmic   | Natural     | Keyword /    | Visual        |
|                |                  | / Keyword   |               | English     | Message Pass | Drag-&-Drop   |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Array Base     | 0-Based          | 1-Based     | 1-Based       | 1-Based     | 1-Based      | 1-Based       |
| Indexing       | (Bipolar)        | (Positive)  | (Positive)    | (Natural)   | (Ordinal)    | (Visual)      |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Dispatch Model | Single Dispatch  | Single      | Multiple      | Rule-Based  | Single       | Message       |
|                |                  | Dispatch    | Dispatch      | Pattern     | Dispatch     | Dispatch      |
|                |                  |             |               | Match       |              |               |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Parsing        | LL(1) / PEG      | One-Pass    | Top-Down      | Natural NLP | Recursive    | Direct AST    |
| Paradigm       | Grammar          | Recursive   | FemtoLisp     | Pre-Parser  | Descent      | Serialization |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Value Model    | Heap Object      | 16-Byte     | 64-Bit Tagged | Bytecode    | Tagged       | JavaScript V8 |
|                | (PyObject)       | Tagged      | Ptr           | Records     | Pointer      | Objects       |
|                |                  | Union       |               |             |              |               |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| VM Execution   | Switch-Case      | Switch-Case | Native LLVM   | Z-Machine   | Bytecode     | Browser JS    |
| Engine         | Bytecode VM      | Bytecode VM | JIT Compiler  | Glulx VM    | Switch VM    | Interpreter   |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Native IDE     | External         | External    | External      | Custom GUI  | Integrated   | Visual Web    |
| Tooling        | (Pyright)        | (Lua-LSP)   | (LanguageSrv) | IDE only    | Image Env    | Canvas        |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+
| Zero-Install   | Pyodide          | Fengari     | Unavailable   | WebGlulx    | SqueakJS     | Native Web    |
| Browser WASM   |                  | (\~2MB)     |               | (\~3 MB)    | (\~15 MB)    | HTML5 Canvas  |
|                | (\~30 MB)        |             | (\> 100 MB)   |             |              |               |
+----------------+------------------+-------------+---------------+-------------+--------------+---------------+

: []{#_Toc238667467 .anchor}Table 1 Architectural and Ergonomic
Comparison of Scripting and Educational Languages

Existing language landscape is analyzed with synthesized result as shown
in Table 1, which shows a distinct structural void. Visual environments
do not allow syntax errors, but hinder the transfer to engineering based
on text. Industrial scripting languages offer very strong run-time
features, but create barriers to 0-based indexing, single dispatch
hierarchies, and high memory usage. Naturalistic languages (Inform 7)
have features of natural sentence structure, but their pattern-matching
engines are slow and non-deterministic, only capable of handling natural
pattern matching. As a result, no programming language exists that
provides 1-based bipolar indexing, natural multi-word phrasal
subroutines, multiple dispatch polymorphism and systems-level C
execution throughput that is lightweight and has no dependency.

## Theoretical Foundations of Language Parsing

### Classical Parsing Paradigms (LL, LR) and Grammar Rigidity

The traditional compiler frontends usually parse the source text in
order to create an Abstract Syntax Tree (AST) from the source text
according to a formal grammar and parsing algorithms (Aho et al., 2006):

1.  Top-Down Predictive Parsers (LL($k$)): From the root to the leaves
    build the parse tree using the lookahead tokens. LL($k$) parsers are
    easy to build using Recursive Descent, but cannot be built for a
    left-recursive grammar rules ($A \rightarrow A\alpha$) without going
    into infinite recursion, and must be grammatically transformed
    (left-factored and eliminate left-recursion) in order to be used.

2.  Bottom-Up Parsers (LR($k$), LALR(1)): Build a parse tree from leaves
    to root, based on a set of shift-reduce tables that have been built
    by a tool such as Yacc or Bison. Left-recursion and more complex
    classes of context-free grammars are supported by LR parsers, but
    error recovery is complex, often the diagnostic reporting is
    inadequate, and it is not possible to dynamically extend the grammar
    at runtime because of the static state-table pre-generation (Grune &
    Jacobs, 2008).

Classical parsers have combinatorial rule explosion for natural language
or phrasal syntaxes. In natural language, subroutines can be several
words in length, separated by spaces and in the middle of which are
expressions (e.g., *calculate (x) plus (y) multiplied by (z)* ).
Classical BNF grammar has a lot of non-terminals for each permutation of
the sequences of keywords, which results in significant grammatical
ambiguity (shift/reduce conflict) and parsing performance loss.

### Vaughn Pratt's Top-Down Operator Precedence (TDOP)

The desire to be able to parse such a rigid, structured language led
*Vaughn Pratt* (1973) to develop the Top-Down Operator Precedence
(*TDOP*) parsing technique, also known as Pratt Parsing.

Unlike production-rule grammars, Pratt parsing is based on relating
parsing semantics and numeric binding powers directly to lexical tokens:

- Prefix Parselets (nud --- Null Denotation): Specify the parsing of a
  token when it appears in a prefix (null denotation) position, which is
  at the beginning of the expression, for example, literal numbers,
  identifiers or unary operators.

- Infix Parselets (led --- Left Denotation): These are used to specify
  how a token is interpreted when it appears in an infix or postfix
  position (after another token in an expression, like a binary
  operator, call to a function, or an index in a subscript).

The left and right binding powers $lbp(T)$ and $rbp(T)$ of each infix
token $T$ are structurally assigned. The main parsing function
$\text{parseExpression}(p)$ is recursive, and will eat up tokens until
it reaches a token with a higher binding power than the current
precedence level.

$$\text{parseExpression}(p)\text{=}\left\{ \begin{matrix}
\text{left} \leftarrow \text{nud}(\text{currentToken}) \\
\text{while}p\text{<}lbp(\text{peekToken}()): \\
\text{token} \leftarrow \text{advance}() \\
\text{left} \leftarrow \text{led}(\text{token},\text{left}) \\
\text{return left}
\end{matrix} \right.\ $$

The advantages of Pratt parsing are that:

1.  Dynamic Precedence Handling: Complex precedence of binary operators
    (addition, multiplication and exponentiation) is handled cleanly
    without nesting of grammar production chains.

2.  Associativity Control: Left-associative operators obey
    $lbp\text{=}rbp$, whereas right-associative operators obey
    $rbp\text{=}lbp - 1$.

3.  Linear Time Complexity: Pratt parsing can achieve deterministic time
    complexity based on the number of tokens (Nystrom, 2021), without
    using any backtracking.

### Deterministic Prefix Tries

Pratt parsing does very well with binary and unary operators, but can\'t
natively cope with complex multi-word statements or subroutines which
mix literal identifier tokens and arbitrary expressions.

The Prefix Trie (Fredkin, 1960) and the associated Aho-Corasick
automaton (Aho & Corasick, 1975) are known data structures that are used
in standard lexical analysis and string matching to deterministically
match sequences of characters (or tokens) against a set of known
sequences. A Prefix Trie is a tree data structure, whose paths along the
tree form a valid sequence of elements and which can be used to
efficiently find the longest path that matches a string in $O(K)$ time
(where $K$ is the length of the sequence) without backtracking.

In the world of parsing theory, Prefix Tries are very useful when
tokenizing to identify reserved keywords or operators that consist of
multiple characters. The only thing that traditional Prefix Tries can
match are literal sequences. They don\'t have the ability to process
recursive and dynamic grammatical structures, like the ability to
evaluate nested mathematical expressions enclosed in \"(\" and \")\".

Therefore, no previous work has successfully shown the efficient
single-pass linear performance of a Prefix Tries with Top-Down Operator
Precedence parsing, that is, a generalized solution that can resolve all
the dynamic multi-word subroutines (phrasal functions) in a single
linear pass. This is an architectural constraint that gives rise to the
main research gap addressed by the *MOON* compiler, in Chapter 3.

## Virtual Machine Execution Models and Instruction Dispatch

### Stack-Based Versus Register-Based Virtual Machines

Process Virtual Machines (PVMs) interpret the instructions of the
bytecode in two basic architectural models (Shi et al., 2008):

1.  Stack-Based Virtual Machines (e.g., JVM, Python VM, CLR): An
    evaluation stack is used to push operands on to and pop them off.
    The operations get their input data from the top of the stack and
    push the result onto the top of the stack:

  -----------------------------------------------
  OP_GET_LOCAL 0 ; Push local variable x\
  OP_GET_LOCAL 1 ; Push local variable y\
  OP_ADD ; Pop x and y, push (x + y)\
  OP_SET_LOCAL 2 ; Pop result into local variable
  z
  -----------------------------------------------

  -----------------------------------------------

*Pros*: Compact bytecode instruction encoding (opcodes do not contain
any registers operands indices), simple single pass code generation, and
trivial compiler backend design.

2.  Register-Based Virtual Machines (e.g., Lua 5.0, Android Dalvik):
    Virtual register indexes are specified for source and destination
    operands, just as with physical CPUs:

`ADD  R2, R0, R1    ; R2 = R0 + R1`

*Trade-offs*: Fewer number of dynamic instructions dispatched but larger
number of bytes in binary per instruction (because of 3-register
operands) and complex compiler register allocation algorithms are
required.

The stack-based architecture provides an optimal balance of simplicity,
and compactness for an educational language engine that needs to be
compiled quickly and use little memory: it\'s the most simple and
compact architecture with the highest runtime throughput.

### Instruction Dispatch: Switch Loops Versus Direct-Threaded Code

The instruction dispatch loop is the critical performance component in a
bytecode interpreter, and can be responsible for more than 60% of CPU
cycles in the total execution time (Ertl & Gregg, 2003).

The speed of interpreter execution is determined by the speed of the
instructions\' fetch, decode and dispatch:

1.  Central `switch-case` Dispatch Loop: The interpreter performs a loop
    with a big multi-branch switch structure that is checked against the
    opcode received. Each opcode execution exits by going back to the
    loop header location, which makes an indirect jump to the central
    switch jump table, and the jump table jumps to the next opcode
    handler. This mechanism introduces 2 indirect jumps per bytecode
    instruction, limiting the CPU\'s branch target buffer (which uses a
    dedicated buffer per processor) to only be able to hold a single
    jump.

2.  Direct-Threaded Code (Computed GOTO): In modern compilers, address
    resolution for labels-as-values is supported by creating an internal
    table with the addresses of the opcodes\' handlers. The opcodes are
    terminated with an explicit direct jump to the address of the next
    instruction (goto dispatchTable\[ip++\]). This removes the jump
    table (indirect branch) bottleneck and spreads indirect branches
    over separate opcode handlers.

### Branch Target Buffer (BTB) Exploitation and Pipeline Stall Reduction

The basic performance benefit of Direct Threading is the nature of the
hardware architecture of today\'s out-of-order superscalar CPUs. The
Branch Target Buffer (BTB) is a part of modern processors that can
predict the destination of a branch instruction before the instruction
decode phase is completed (Hennessy & Patterson, 2017).

In a central `switch-case` loop:

- The dispatches of all the instructions are from the same single
  indirect jump instruction at the switch header.

- The target address is constantly changing due to the way the opcodes
  are generated (OP_ADD, then OP_SET_LOCAL, then OP_JUMP); this causes
  the CPU to keep on overwriting its hardware BTB and mispredicts the
  target address.

- If the CPU makes a misprediction, the instruction pipeline is flushed,
  which costs about 15 to 25 clock cycles per instruction of the BTB.

In Direct-Threaded code:

- Each and every opcode handler has its very own separate DISPATCH()
  indirect jump instruction.

- Each BTB history entry in the CPU is for an exit jump of each opcode.

- If some instructions frequently follow each other in compiled code
  (e.g., OP_GET_LOCAL is followed by OP_ADD more often than not, and
  OP_ADD is followed by OP_GET_LOCAL more often than not), the hardware
  branch predictor will do very well, with a prediction accuracy \> 90%,
  and there will be no pipeline bubble.

Ertl and Gregg (2003) have shown that on x86_64 architectures
direct-threaded computed-goto dispatch can be up to 15% to 30% faster
than switch-case dispatch.

## Dynamic Value Representation Paradigms

### Traditional Tagged Unions and Memory Alignment Penalties

A variable can hold any kind of value in dynamically typed languages
(number, Boolean, string, list, object instances). The implementation of
a value traditionally uses a Tagged Union: a tag is a discriminating
explicit type, and a union is a payload field of the concrete primitive
or a heap pointer.

In today\'s 64-bit memory alignment requirements, tagged unions require
a significant amount of memory overhead:

- Type Discriminant Alignment Padding: A typical type Enum is only 1 to
  4 bytes long, and the compiler has to pad between the tag and the
  payload union by 4 to 7 bytes because of the alignment requirements
  for 64-bit pointers and numbers with double-precision IEEE 754
  floating-point format.

- 16-Byte Footprint Expansion: The minimum memory size of a tagged union
  is 16 bytes that are needed to store either an 8-byte floating point
  number, an 8-byte pointer, or a single 1-bit Boolean flag.

This will have some high-cost architectural penalties:

1.  Memory Inflation: Each of the stack slots, local variable registers
    and collection elements uses 16 bytes of RAM, which doubles the
    memory usage of the baseline runtime environment.

2.  CPU L1/L2 Cache Line Underutilization: Each of these value
    descriptors is 16 bytes, and a typical 64-byte CPU cache line can
    have at most 4 value descriptors stored at a time. Eight-byte
    values, however, have eight elements per cache line, increasing
    cache residency and minimizing cache misses in compute intensive
    loops.

3.  Data Movement Latency: In order to push, pop and copy 16-bytes
    across virtual machine evaluation stacks, a number of CPU register
    moves, which are unnecessary, have to be done per bytecode
    instruction (Nystrom, 2021).

### IEEE 754 Double-Precision NaN-Boxing and Pointer Tagging

Modern high performance virtual machines such as WebKit JavaScript Core,
Lua JIT and Spider Monkey use NaN-Boxing to remove the tagging overhead
from the union.

NaN-boxing is based on the formal bitwise representation of the IEEE 754
standard for double-precision floating-point numbers. A float is a
standard 64-bit floating-point number, and is organized as follows:

$$\begin{matrix}
\text{Sign (1 bit)} & \text{Exponent (11 bits)} & \text{Mantissa / Fraction (52 bits)} \\
s & e_{10}e_{9}\ldots e_{0} & f_{51}f_{50}\ldots f_{0} \\
 & & 
\end{matrix}$$

Under IEEE 754:

- If all 11 exponent bits are set to 1 ($e\text{=}0x7FF$), the value
  represents **Not-a-Number (NaN)** or **Infinity**.

- If the most significant bit of the mantissa ($f_{51}$) is set to 1,
  the value is a **Quiet NaN (QNAN)**, which propagates through
  arithmetic operations without triggering hardware exceptions of the
  CPU.

- The remaining 51 bits of the mantissa are completely ignored by the
  CPU hardware and can be used to store arbitrary payload data!

In modern 64-bit computing architectures (x86_64 and ARM64), virtual
memory addresses only use the lower **48 bits** (spanning a massive 256
Terabytes of address space), with the upper 16 bits set to zero
(Hennessy & Patterson, 2017).

Virtual memory address in modern 64-bit computing architecture (x86_64
and ARM64) only use the bottom 48 bits (or a massive 256 Terabytes of
address space) and the top 16 bits are always zero (Hennessy &
Patterson, 2017).

NaN-boxed virtual machine architectures store all of the dynamic data
types in a single 64-bit word, setting the Sign Bit ($s\text{=}1$) and
the QNAN mask, and using the lower bits of the word as the heap pointer:

$$\text{Value=}\left\{ \begin{matrix}
\text{Raw 64-bit IEEE 754 Double} & \text{if}(\text{Value\&QNAN}) \neq \text{QNAN} \\
\text{NIL} & \text{ifValue=QNAN|}1 \\
\text{FALSE} & \text{ifValue=QNAN|}2 \\
\text{TRUE} & \text{ifValue=QNAN|}3 \\
\text{Heap Object Pointer}(Obj\text{*}) & \text{if}(\text{Value\&}(\text{SIGN\_BIT|QNAN}))\text{=}(\text{SIGN\_BIT|QNAN})
\end{matrix} \right.\ $$

Table 2 contrasts the performance metrics of NaN-boxing against
traditional tagged unions:

  -----------------------------------------------------------------------
  Metric / Characteristic 16-Byte Tagged Union    64-Bit NaN-Boxing
  ----------------------- ----------------------- -----------------------
  Value Size in Memory    16 Bytes (128 Bits)     8 Bytes (64 Bits)

  Stack Slot Memory       100% Overhead           50% Reduction (Optimal)
  Footprint                                       

  L1 Cache Density (64B   4 Values per Line       8 Values per Line
  Line)                                           

  Number Extraction       Memory read + Tag Check Zero-Cost (Direct Cast)
  Overhead                                        

  Register Passing        2 CPU Registers / Copy  1 CPU Register (XMM/R)
  Efficiency                                      
  -----------------------------------------------------------------------

  : []{#_Toc238667468 .anchor}Table 2 Memory Footprint and Access
  Latencies of Value Representation Techniques

High performance virtual machine architectures make 50% of reduction in
the footprint of the stack memory and maximize the utilization of CPU\'s
cache line by using NaN-boxing.

## Memory Management and Garbage Collection Theory

### Tri-Color Marking Invariants and Heap Graphs

Dynamic programming languages enable software engineers to free
themselves from manual memory reclamation (malloc/free), by using an
automated Garbage Collector (GC) that reclaims memory used by objects
that are no longer \"reachable\" by the running program (Jones et al.,
2012).

Tri-Color Abstraction is a model of heap memory suggested by Dijkstra et
al. (1978), a directed graph whose nodes are the allocated objects and
directed edges indicate a reference:

![[]{#_Toc238667523 .anchor}Figure 1 Tri-Color Garbage Collection
Invariants in Dynamic
Heaps](./images/media/image1.png){width="3.912791994750656in"
height="5.856747594050744in"}

There are three conceptual colors for all heap objects:

1.  White: Unvisited objects. Initially all objects in the heap are
    White. Mark phase: Any remaining White objects will be garbage and
    must be swept at the end of the mark.

2.  Gray: Find objects that can be reached from root set that haven\'t
    been traversed by child references. The active collector worklist is
    made up of gray objects.

3.  Black: Objects that can be reached from others that have been fully
    explored (fully traversed). Black items will be assured to last in
    the current collection.

The basic Tri-Color Invariant presumes that:

$$\text{No Black object may contain a direct reference to a White object without an intervening Gray object.}$$

### Call-Stack Recursion Hazards Versus Explicit Gray Worklists

Recursive depth-first traversal of the heap graph is the traditional way
to implement a Mark and Sweep garbage collector:

`Algorithm 2.1: Naive Recursive Graph Traversal (Call-Stack Bound)`*\*
\
Procedure MarkObject(Object):\
If Object is Null or Object.IsMarked is True Then\
Return\
End If

Object.IsMarked = True\
For Each ChildObject in Object.References Do\
MarkObject(ChildObject) // Recursive descent into host call stack!\
End For\
End Procedure

Recursive marking is conceptually simple, but has a particularly
important *Call-Stack Recursion Hazard*.

- Recursive descent will allocate a physical execution frame on the host
  operating system\'s call stack for each level of depth in programs
  which allocate deeply nested data structures such as singly-linked
  list containing 50,000 nodes, or deeply nested tree structures. This
  is a quick consumption and can consume the fixed OS stack limits
  (between 2 MB and 8 MB) and cause an irrecoverable SIGSEGV - "*Stack
  Overflow*" crash.

Production virtual machines instead use an **Iterative Gray Stack
Worklist** architecture (Nystrom, 2021), to eliminate this
vulnerability. The runtime uses an explicit, dynamically-sizable
worklist on the heap rather than the host language\'s call stack:

The iterative worklist architecture ensures deterministic memory safety
regardless of the topology of objects traversed and the number of levels
of object call stacks in the operating system.

`Algorithm 2.2: Iterative Gray Worklist Traversal (Non-Recursive & Safe)`\
\
Procedure MarkObject(CollectorState, Object):\
If Object is Null or Object.IsMarked is True Then\
Return\
End If\
\
Object.IsMarked = True\
CollectorState.GrayStack.Push(Object) // Push to explicit heap worklist\
End Procedure\
\
Procedure TraceReferences(CollectorState):\
While Not CollectorState.GrayStack.IsEmpty() Do\
CurrentObject = CollectorState.GrayStack.Pop()\
For Each ChildObject in CurrentObject.References Do\
MarkObject(CollectorState, ChildObject)\
End For\
End While\
End Procedure

## Summary of Literature and Identified Research Gap

After extensive review of literature, it is observed that there exists a
gap in the literature and engineering in present-day programming
language system:

1.  The Syntactic Divide: We saw that there are two extremes for
    educational languages:

    a.  Visual block languages (Scratch) that eliminate a lot of syntax
        errors, but suffer from transfer deficits to programming
        textually.

    b.  Industrial scripting languages (Python, Java, C++) that require
        a lot of syntactic boilerplate, strict token placement rules,
        and 0-based offset indexing barriers.

2.  The Natural Phrasal Parsing Challenge: Both previous
    natural-languages (AppleScript, Inform 7), were syntactically
    ambiguous, or had pattern matching engines which were too slow and
    nondeterministic for high-throughput algorithmic computing.

3.  The Systems Performance Deficit in Educational Runtimes: Over the
    years, pedagogical languages have neglected systems performance, and
    the usual implementation of a system would be based on naive 16-byte
    tagged union structs, which would require a lot of RAM, and
    execution loops that would be littered with switch statements
    causing many times of pipeline stalls.

To fill this basic need, this research is based on the design,
formalization and implementation of *MOON* programming language. In this
context, the architecture of *MOON* is described and synthesized as
formulated in Chapter Three, taking in all these theoretical principles
to make it part of a coherent and high-performance system.

# CHAPTER THREE: SYSTEM DESIGN AND METHODOLOGY

## Introduction

This chapter discusses the formal grammar, systems engineering
methodology, algorithmic mechanisms and architectural design of the
*MOON* programming language and its execution environment.

The methodological framework and design are discussed and their
justification is presented in Section 3.2, which also shows how the
proposed architecture compares with current language baselines. The
high-level 6-stage compiler and virtual machine architecture is given in
Section 3.3. The formal language specification, lexical rules, the
taxonomy of tokens and the full Extended Backus-Naur Form (EBNF) grammar
are defined in section 3.4. The rest of the book offers detailed designs
of the various subsystems of the zero-allocation scanner, SigTrie-guided
Pratt parser, AST-to-bytecode code generator, direct-threaded virtual
machine with NaN-boxing, iterative mark-and-sweep garbage collector,
dynamic blueprint type system, native standard library interface,
embedded Language Server Protocol (LSP) daemon, and WebAssembly browser
runtime. The methodological design is summarized in Section 3.14.

## Methodological Framework and Design Justification

### Design Philosophy and Architectural Objectives

In *MOON*, four fundamental principles of design are in effect:

1.  Minimization of Cognitive Load: Its syntax mirrors a standard
    English whiteboard *pseudocode*, focusing on eliminating punctuation
    noise (e.g. semicolons, curly braces, excessive parentheses) and
    aligning array indexing with human natural counting (1-based
    indexing).

2.  Deterministic Phrasal Expressiveness: The definitions of subroutines
    allow for support of natural multi-word patterns that have
    positional arguments without compromising linear time deterministic
    parsing.

3.  High-Throughput Systems Execution: The execution efficiency does not
    suffer for pedagogical readability. The runtime features low-level
    systems optimizations such as cache-friendly evaluation stacks,
    open-addressing hash tables, direct-threaded dispatch of
    instructions using computed goto and 64-bit IEEE 754 NaN-boxing.

4.  Zero-Friction Educational Accessibility: The language toolchain is
    able to be compiled to WebAssembly for embedding into zero-install
    web browsers with Asyncify fiber support for interactive terminal
    input and has an embedded Language Server Protocol (LSP) daemon to
    enable real-time diagnostics and autocomplete in the IDE.

### Architectural Comparison of Proposed System Against Literature Baselines

In order to give credence to the choices reflected in the *MOON*
architecture, a comparison to the architectural principle of the main
language baselines discussed in Chapter Two is presented in Table 3,
which shows the chosen system in comparison to the aforementioned
language baselines with respect to the following 10 architectural
dimensions.

  --------------------------------------------------------------------------------------------------------------------
  Dimension /      Python 3.12      PUC-Rio Lua 5.4     Julia 1.10      Inform 7       Scratch 3.0   *MOON* (Proposed
  Feature                                                                                            Work)
  ---------------- ---------------- ------------------- --------------- -------------- ------------- -----------------
  Primary Paradigm Multi-paradigm   Procedural / Script Multiple        Natural        Visual        *Pseudocode*
                   OOP                                  Dispatch        Rule-Based     Block-Based   Multi-Paradigm

  Syntax Paradigm  Rigid Indented   Keyword-delimited   Mathematical /  Unstructured   Graphical     Natural
                                                        Algorithmic     Prose          Drag-Drop     *Pseudocode*

  Phrasal          Unsupported      Unsupported         Unsupported     Heuristic      Unsupported   Deterministic
  Subroutines                                                           Match                        SigTrie

  Array Indexing   0-based bipolar  1-based cardinal    1-based         N/A (Rule      1-based       1-based bipolar
  Base                                                  cardinal        Sets)          ordinal       

  Execution Engine Bytecode         Register Bytecode   LLVM JIT        Z-Machine /    JavaScript    Direct-Threaded
                   Interpreter      VM                  Compiler        Glulx VM       Web VM        VM

  Instruction      Switch Loop      Switch Loop         Native Machine  Switch Loop    Event Loop    Direct Computed
  Dispatch                                              Code                                         GOTO

  Value            24-40B PyObject  16-Byte Tagged      64-Bit Tagged   16/32-Bit Word JS Dynamic    64-Bit NaN-Boxing
  Representation   Heap             Union               Words           Store          Objects       

  Memory           RefCount +       Incremental         Generational    Static Linear  Host Browser  Non-Recursive
  Management       Cyclic GC        Mark-Sweep          Mark-Sweep      Heap           Gc            Gray GC

  Tooling          External         External (lua-lsp)  External        Monolithic IDE Web Sandbox   Embedded Native
  Architecture     (Pyright)                            (LanguageSrv)   App            Canvas        LSP

  Web / Browser    Heavy (Pyodide   Embedded / Web      Unsupported /   Specialised    Native HTML5  Micro WASM
  Host             WASM)            (WASM)              Server          Glulx JS       Canvas        Asyncify
  --------------------------------------------------------------------------------------------------------------------

  : []{#_Toc238667469 .anchor}Table 3 Architectural Comparison of
  Proposed System Against Literature Baselines

As demonstrated in Table 3, *MOON* uniquely occupies the architectural
sweet spot: combining a natural readability and similar characteristics
of *pseudocode* with the systems performance of NaN-boxed,
direct-threaded virtual machines implemented programming language.

## High-Level System Architecture

The *MOON* execution model is comprised of 6 stages in a modular,
feed-forward fashion that convert human-readable source code to
optimized bytecode, and then run the optimized code inside a
high-throughput direct-threaded virtual machine.

The overall architecture of *MOON* is a feed-forward multi-tier
compilation and execution system designed to be high throughput, memory
predictable and rich in expressive human-centric language semantics, as
illustrated in *Figure 2*. The pipeline starts off with the Source
Memory Buffer, where stream of raw UTF8 source text files (\*.moon) are
fed to a high-performance Zero-Allocation Scanner. The scanner reads
Token Slices without any extra heap allocations, and works directly on
sliding window character pointers into the source buffer. It recognizes
tokens in the 36-keyword lexicon, enforces column-aligned multiline
comment blocks ((), no closing keywords required), and runs a state
machine to keep track of the number of nested string interpolations
across TOKEN_STRING_OPEN, TOKEN_STRING_MIDDLE and TOKEN_STRING_CLOSE
tokens.

A hybrid dual-engine Pratt Parser & SigTrie DFA is used to generate the
resulting Token Slices for use by the next phase, the Syntactic Analysis
phase. This combines the Top-Down Operator Precedence (Pratt parsing)
with 12 different operator bindings together with a deterministic
Signature Prefix Trie (SigTrie DFA). The SigTrie DFA is able to
disambiguate natural multi-word phrasal subroutines, infix phrases and
possessive extension methods in $O(k)$ lookup time ($k$ is the phrase
token length). Delimiter-bounded lookahead parsing
(parseSpacedIdentifier) and expression boundary guards
(canStartExpression) determine whether multiple variable identifiers and
overloaded phrasal signatures are coexisting, by eliminating the need
for speculative backtracking from the parsing context, and resolve them
deterministically. The parser converts the valid token stream into an
Abstract Syntax Tree (AST) with uniform tagged-union Node structures,
which are typed.

AST construction is followed by a compiler performing Scope & Local
Resolution pass. In this stage, compiler keeps the lexical scopes in
contiguous stack local arrays and determines the binding of the symbols.
The Code Generator then works on the resolved AST to recursively
traverse the AST to generate compact Bytecode Chunks & Inline Caches.
Constant pool deduplication, backpatching forward jumps for structured
control-flow constructs and inline caches for optimized runtime lookups
in this generation step. Special sequences of bytecodes are generated to
support *MOON*-specific runtime semantics such as ghost frame scope
sliding, multiple-variable unpacking, and sticky comparison subject
registers (OP_PUSH_STICKY, OP_LOAD_STICKY, OP_POP_STICKY) which avoid
side-effect duplication in chained inequality evaluations.

![[]{#_Toc238667524 .anchor}Figure 2 Complete 6-Stage Compiler and
Virtual Machine Execution
Pipeline](./images/media/image2.png){width="4.058024934383202in"
height="7.977435476815398in"}

Lastly, the execution at runtime is invoked when the Bytecode Chunks &
Inline Caches go through a Computed Goto Dispatch machine and into the
Direct-Threaded VM. This direct-threaded code dispatch works without any
branch misprediction overheads found in the conventional switch-based
dispatch loop and uses GCC/Clang computed goto address tables (&&label).
The numbers, Booleans, nil and 48-bit heap pointers are all packed into
a single machine word using a 64-bit IEEE 754 NaN-boxing scheme in the
Direct-Threaded VM. The garbage collector is an iterative mark-and-sweep
collector that is based on an explicit heap-allocated gray stack
worklist to ensure constant C execution-stack overhead during cyclic
object traversals with support of binary string rope tree concatenation.
At the same time the system provides the compiler pipeline with external
developer ecosystems via an embedded JSON-RPC 2.0 Language Server
Protocol (LSP) daemon, the built-in standard library modules and an
Emscripten Asyncify enabled WebAssembly bridge for interactive browser
execution.

The formal structural and context free rules of the allowed *MOON*
source text need to be formally and grammatically defined before this
multi stage pipeline can ingest, transform and run arbitrary programs.
The full formal language specification, lexical token taxonomy,
context-free EBNF production rules and operator precedence hierarchies
which provide the basis for the language are detailed in the following
section.

## Formal Language Specification and Grammatical Syntax

*MOON*\'s language specification provides a formal and grammatical
contract between the human-readable algorithmic *pseudocode* to the
determinist machine compilation. It tries to close the \"cognitive gap\"
between the pseudo-code used on a whiteboard and actually implementable
software by using a syntax that is natural to the English sentence flow,
cardinal indexing (as in 1-based arrays), visually clear, and uses an
unambiguous context-free grammar which has no speculative backtracking
to support one-pass deterministic parsing.

### Lexical Grammar and Token Taxonomy

The aim of *MOON*\'s lexical structure is to be as easy to read visually
as possible and as machine-friendly as possible. The lexical analyzer
consumes the UTF-8 source text, and divides the character stream into
discrete lexical tokens, classified into six different structural
classes.

Each of the six kinds of tokens defined in Table 4 is used for a
particular task in the compilation process:

+--------------+-------------------------------------------------------+
| Token        | Lexical Patterns & Token Identifiers                  |
| Category     |                                                       |
+:=============+:======================================================+
| Keywords     | add, and, as, be, break, by, each, else, end, false,  |
|              | for, from, give, if, in, is, keep, let, load, mod,    |
|              | nil, not, or, quit, set, skip, then, to, true, type,  |
|              | unless, until, update, while, with                    |
+--------------+-------------------------------------------------------+
| Literals     | Numeric (42, 3.14159, 0xFF, 0b101)                    |
|              |                                                       |
|              | Boolean (true, false)                                 |
|              |                                                       |
|              | Nil (nil)                                             |
|              |                                                       |
|              | String (\"Hello\", \"Score: \`score\`\",              |
|              | \'\'\'multiline\'\'\')                                |
+--------------+-------------------------------------------------------+
| Identifiers  | Standard Alphanumeric: \[a-zA-Z\_\]\[a-zA-Z0-9\_\]\*  |
|              |                                                       |
|              | Multi-Word Spaced Variables (e.g., student name,      |
|              | current score)                                        |
+--------------+-------------------------------------------------------+
| Operators    | Arithmetic (+, -, \*, /, %, mod), Comparison (==, !=, |
|              | \<, \<=, \>, \>=, is, is not), Logical (and, or, not, |
|              | !), Cast (as)                                         |
+--------------+-------------------------------------------------------+
| Delimiters   | Parentheses ( ) Brackets \[ \] Braces { } Colon :     |
|              | Comma , Dot .                                         |
+--------------+-------------------------------------------------------+
| Synthetic /  | TOKEN_STRING_OPEN, TOKEN_STRING_MIDDLE,               |
| Flow         | TOKEN_STRING_CLOSE, TOKEN_NEWLINE, TOKEN_COMMENT,     |
|              | TOKEN_ERROR, TOKEN_EOF                                |
+--------------+-------------------------------------------------------+

: []{#_Toc238667470 .anchor}Table 4 Complete Token Taxonomy and
Classification

The six token categories established in Table 4 fulfill specific
operational roles within the compilation pipeline:

1.  Keywords (36): *MOON* sets up a list of 36 reserved words, which
    consist of common English verbs/prepositions (e.g., let, be, set,
    to, give, update, add, by, keep, quit, skip, unless, until, with,
    load, mod). The language gets rid of exotic punctuation symbols
    (like ';', ':=', '+=') in favor of the more easily-readable lexical
    keywords. In lexical scanning, all 36 keywords can be recognized in
    $O(L)$ time using an internal fast keyword trie (where $L$ is the
    length of keyword character), during the scanning process.

2.  Literals: The lexical scanner is able to recognize comprehensive
    literal representations:

    a.  *Numeric Literals*: Standard IEEE 754 64-bit double-precision
        floating-point numbers in decimal integer format (`42`),
        fractional floating-point format (`3.14159`), hexadecimal
        notation (`0xFF`), and binary notation (`0b101101`).

    b.  Decimal integers (42, 67), Hexadecimal (0xFF), fractional
        floating-point (3.14159) and binary notation (0b101101), all
        standard IEEE 754 64-bit double-precision floating-point
        numbers.

    c.  *Boolean and Sentinel Literals*: Explicit Boolean truth values
        (`true`, `false`) and a literal value for empty (`nil`).

    d.  *Textual Literals*: Single-line double-quoted strings
        (`"Hello, World!"`), multiline raw string blocks bounded by
        triple single-quotes (`'''...'''`), and backtick-delimited
        interpolated string expressions (`` "Result: ` ``x + y\``"`).

3.  Identifiers: *MOON* accepts standard alphanumeric identifiers
    (`[a-zA-Z_][a-zA-Z0-9_]*`) a string that begins with a letter or
    underscore, followed by zero or more letters, numbers, or
    underscores, followed alongside multi-word spaced identifiers (e.g.,
    `student name`, `current score`, `maximum retry count`). Spaced
    identifiers allow programmers to write natural variable names
    without relying on artificial casing conventions such as camelCase
    or snake_case.

4.  Operators: The following are all operators in the operator set:
    binary arithmetic (+, -, \*, /, mod,), rich relational comparisons
    (=, \<, \<=, \>, \>=, is, is not), Boolean logic (and, or, not), the
    universal type casting operator (as).

5.  Delimiters: Structural syntax uses parentheses ( ), square brackets
    \[ \], curly braces { }, colons :, commas (,), dot (.) and
    possessive apostrophe (\'s) in various ways: parentheses are used to
    group expressions and argument lists; square brackets are used to
    create list literals and to access list elements by index or slices;
    curly braces create dictionary literals and are used to instantiate
    blueprints; colons : are used to specify block initiations and type
    annotations; commas are used to separate sequences; dot is used to
    access elements of lists; possessive apostrophe is used to access
    elements of natural objects.

6.  Synthetic and Flow Control Tokens: The scanner will emit synthetic
    boundary tokens to control complex lexical states without heap
    allocations. These are TOKEN_STRING_OPEN, TOKEN_STRING_MIDDLE, and
    TOKEN_STRING_CLOSE for string interpolation chunks, TOKEN_NEWLINE
    for statement termination and TOKEN_EOF for stream termination.

### Formal Context-Free EBNF Grammar

Extended Backus-Naur Form (EBNF) is used to formally specify the
syntactic structure of *MOON*. The grammar is left-recursive-free and
unambiguous, and can be parsed deterministically from the top-down in
$O(N)$ linear time with respect to the number of tokens $N$ using
Top-Down Operator Precedence (*TDOP*) .

The following EBNF specification uses the following symbols: { \... }
means zero or more repetitions, \[ \... \] means an optional element, \|
means alternation and , means sequential concatenation:

`MOON`` PROGRAMMING LANGUAGE: FORMAL EXTENDED BACKUS-NAUR FORM (EBNF)`\
\
program = { statement \| NEWLINE } , EOF ;\
\
statement = declaration_stmt\
\| assignment_stmt\
\| mutation_stmt\
\| control_flow_stmt\
\| subroutine_def\
\| extension_def\
\| type_def\
\| load_stmt\
\| expression_stmt ;\
\
(\* \-\-- Declarations, Assignments, and Mutations \-\-- \*)\
declaration_stmt = \"let\" ( var_binding \| subroutine_def \|
extension_def ) ;\
var_binding = spaced_ident_list \"be\" expression_list ;\
assignment_stmt = \"set\" target_list \"to\" expression_list \[
statement_modifier \] ;\
mutation_stmt = \"add\" expression \"to\" target \[ statement_modifier
\] ;\
\
spaced_ident_list = spaced_identifier { \",\" spaced_identifier } ;\
target_list = target { \",\" target } ;\
expression_list = expression { \",\" expression } ;\
\
target = spaced_identifier\
\| postfix_expr \"\[\" expression \[ \"to\" expression \[ \"by\"
expression \] \] \"\]\"\
\| postfix_expr \".\" identifier\
\| postfix_expr \"\'\" \"s\" identifier ;\
\
(\* \-\-- Control Flow Structures \-\-- \*)\
control_flow_stmt = if_stmt\
\| unless_stmt\
\| while_stmt\
\| until_stmt\
\| for_stmt\
\| break_stmt\
\| skip_stmt\
\| give_stmt ;\
\
if_stmt = \"if\" expression \":\" block\
{ \"else\" \"if\" expression \":\" block }\
\[ \"else\" \":\" block \] \"end\" ;\
\
unless_stmt = \"unless\" expression \":\" block\
\[ \"then\" \":\" block \] \"end\" ;\
\
while_stmt = \"while\" expression \":\" block \"end\" ;\
until_stmt = \"until\" expression \":\" block \"end\" ;\
\
for_stmt = \"for\" \"each\" identifier \[ \",\" identifier \] \"in\"
expression \":\" block \"end\"\
\| \"for\" \"each\" identifier \"from\" expression \"to\" expression \[
\"by\" expression \] \":\" block \"end\" ;\
\
break_stmt = ( \"break\" \| \"quit\" ) \[ statement_modifier \] ;\
skip_stmt = \"skip\" \[ statement_modifier \] ;\
give_stmt = \"give\" \[ expression \] \[ statement_modifier \] ;\
statement_modifier = ( \"if\" expression ) \| ( \"unless\" expression )
;\
\
block = { statement \| NEWLINE } ;\
\
(\* \-\-- Subroutines & Extension Methods \-\-- \*)\
subroutine_def = phrasal_signature \":\" block \"end\" ;\
extension_def = \"(\" identifier \":\" type_annotation \")\" \"\'\"
\"s\" phrasal_signature \":\" block \"end\" ;\
\
phrasal_signature = \[ \"(\" parameter_list \")\" \] identifier {
signature_segment } ;\
signature_segment = identifier \| \"(\" parameter_list \")\" ;\
parameter_list = parameter { \",\" parameter } ;\
parameter = spaced_identifier \[ \":\" type_annotation \] ;\
\
type_annotation = identifier { \"or\" identifier } ;\
\
(\* \-\-- Type Blueprints & Modules \-\-- \*)\
type_def = \"type\" identifier ( type_alias \| type_struct ) ;\
type_alias = \"is\" type_annotation ;\
type_struct = \":\" { property_decl } \"end\" ;\
property_decl = spaced_identifier \"is\" expression ;\
\
load_stmt = \"load\" STRING ;\
\
(\* \-\-- Expressions & Operators \-\-- \*)\
expression_stmt = expression \[ statement_modifier \] ;\
\
expression = ternary_expr ;\
ternary_expr = range_expr \[ \"if\" expression \"else\" expression \] ;\
\
range_expr = logical_or \[ \"to\" logical_or \[ \"by\" logical_or \] \]
;\
\
logical_or = logical_and { \"or\" logical_and } ;\
logical_and = comparison { \"and\" comparison } ;\
\
comparison = cast_expr { comparison_op cast_expr }\
\
comparison_op = \"is\" \| \"is\" \"not\" \| \"==\" \| \"!=\" \| \"\<\"
\| \"\<=\" \| \"\>\" \| \"\>=\" ;\
\
cast_expr = term { \"as\" type_annotation } ;\
\
term = factor { ( \"+\" \| \"-\" ) factor } ;\
factor = unary { ( \"\*\" \| \"/\" \| \"%\" \| \"mod\" ) unary } ;\
\
unary = ( \"not\" \| \"!\" \| \"-\" \| \"\*\" ) unary\
\| phrasal_infix ;\
\
phrasal_infix = postfix_expr \[ infix_call \] ;\
\
postfix_expr = primary { subscript_op \| member_op \| instantiation } ;\
subscript_op = \"\[\" expression \[ \"to\" expression \[ \"by\"
expression \] \] \"\]\" ;\
member_op = \".\" identifier \| \"\'\" \"s\" identifier ;\
instantiation = \"{\" \[ named_arg_list \] \"}\"\
\| \"with\" \"{\" named_arg_list \"}\" ;\
named_arg_list = named_arg { \",\" named_arg } ;\
named_arg = spaced_identifier \"is\" expression ;\
\
primary = literal\
\| spaced_identifier\
\| phrasal_call\
\| list_literal\
\| dict_literal\
\| comprehension_expr\
\| interpolated_string\
\| \"(\" expression \")\" ;\
\
literal = NUMBER \| STRING \| \"true\" \| \"false\" \| \"nil\" ;\
\
list_literal = \"\[\" \[ expression_list \] \"\]\" ;\
dict_literal = \"{\" \[ dict_entry_list \] \"}\" ;\
dict_entry_list = dict_entry { \",\" dict_entry } ;\
dict_entry = expression \":\" expression ;\
\
comprehension_expr = \"\[\" \"for\" \"each\" spaced_identifier \"in\"
expression \[ \"if\" expression \] \"keep\" expression \"\]\"\
\| \"{\" \"for\" \"each\" spaced_identifier \"in\" expression \[ \"if\"
expression \] \"keep\" expression \":\" expression \"}\" ;\
\
interpolated_string = STRING_OPEN expression { STRING_MIDDLE expression
} STRING_CLOSE ;

An architectural analysis of the EBNF production rules reveals four
structural tiers that characterize the *MOON* grammar:

1.  ***Tier A: Declarations, Assignments, and State Mutations***

> *MOON* introduces variable bindings through a declarative let
> \<identifier\> be \<expression\> construct. State mutations are
> defined by explicit English verbs: set \<target\> to \<expression\>
> for reassignment, update \<target\> \<op\> \<delta\> for arithmetic
> increments/decrements and add \<value\> to \<target\> for appending.
> Multiple assignment is natively supported in comma-separated target
> and expression lists (set x, y to y, x), which will get compiled to
> sequential assignments, using hidden local temporaries on the value
> stack. In addition, trailing postfix statement modifiers (if \<cond\>,
> unless \<cond\>) can be optionally included in all simple statements,
> which enables very compact modifier assertions of the guards (e.g.,
> give total if total \> 0), but avoids nested block indentations.

2.  ***Tier B: Structured Control Flow and Loop Constructs***

> A block scope is started with ':' and ended with the explicit keyword
> 'end', thus making the handling of dangling else problems unambiguous.
> To make deeply nested structures easier to read, *MOON* provides
> optional block terminators such as the Ada blocks, that can be used as
> desired by the user (e.g., *end if, end for, end while, end type*). If
> a mismatch terminator is provided (e.g. end for if) the compiler can
> anticipate the error and stops with a targeted syntax error. There are
> both affirmative conditional (if \... else if \... else \... end if)
> and negative conditional (unless \... else \... end unless).
> Executable iterations are given via conditional loops (while, until)
> and 1-based cardinal for each loops. The loop grammar can be used for
> traversing the collection, as well as for the dictionary key/value
> grammar and the numeric range grammar: for each item in collection:
> \... end for, for each key, value in dictionary: \... end for, for
> each i from 1 to 10: \... end for. give \[expression\] (return) and
> break */* quit (loop termination), and skip (skip to next iteration)
> are used for controlling the flow of programs inside of a subroutine.

3.  ***Tier C: Expression Precedence Hierarchy and Pratt Cascades***

> The evaluation of expressions is done using a 12-level Top-Down
> Operator Precedence (TDOP) cascade. An evaluation of expressions is
> performed using a 12-level Top-Down Operator Precedence (TDOP)
> cascade. Inline ternary (\<val\> if \<cond\> else \<alt\>), Boolean
> logic (or, and), chained comparisons (i=, \<, etc.), explicit type
> casting (as), binary terms (+, -), factors (\*, /, %, mod, where
> string repetition is performed by the \* operator). The main
> expression tier includes list/dictionary literals, interpolated string
> segments, and declarative list comprehensions (\[for each x in numbers
> keep x \* 2 if x \> 0\]), each new features providing filtered
> collections by explicitly keeping only the elements to keep in the
> resulting collection.

4.  ***Tier D: Subroutines, Blueprints, and Modular Architecture***

> The grammar provides a unified syntax for procedural routines,
> object-oriented records and foreign modules. The signatures for
> subroutines are phrasal (let calculate (p) interest at (r): \... end)
> or possessive extension methods (let (x: String)\'s reverse text: \...
> end). Structured record schemas are defined by object blueprints, and
> are initialized by named argument blocks (type Student:\...end).
> External code organization is accomplished by the declarative load
> \"filename\" statement, which compiles and executes external source
> files into its own module namespaces.

### Natural Phrasal Subroutines and Identifier Boundary Semantics

One of the key innovations of the *MOON* grammar is the unification of
the traditional procedural functions and the natural language sentences
in the phrase. In *MOON*, the names of keywords are mixed in with the
names of the parameters to the program\'s subroutines:

\# Natural phrasal definition:\
let calculate (principal: Number) interest at (rate: Number) over
(years: Number):\
let total be principal \* (power of (1 + rate / 100) to years)\
give total\
end\
\
\# Direct execution call:\
let payout be calculate 5000 interest at 7.5 over 10

During compilation the compiler will convert all phrasal signatures to a
deterministic canonical mangled signature to avoid syntactic ambiguity.
Each literal identifier segment is preceded by a #, and each positional
parameter slot is represented by a \$n:

$$\text{Mangled Signature=calculate\$1interest\#at\$1over\$1}$$

This is a canonical string which is a $O(1)$ hash key in the compiler\'s
internal symbol table and in the virtual machine\'s multiple dispatch
global register. Invocations are parsed by following the Signature
Prefix Trie (SigTrie DFA) in $O(K)$ steps (steps are based on the number
$K$ of tokens in the phrase) where each step matches a token to the
registered slots and keywords.

Furthermore, *MOON*'s grammar supports multi-word spaced identifiers
(e.g., `student name`, `current account balance`). To disambiguate
adjacent identifier tokens from phrasal subroutine invocations without
backtracking, the parser implements a deterministic boundary guard
lookahead:

The parseSpacedIdentifier function combines together adjacent
alphanumeric tokens to make one multi-word identifier string when
parsing a variable identifier.

If the following token is an \'assignment\' token ('be', 'to', 'is'), a
\'mutation\' token ('by'), a \'block\' token (':', ',', 'end'), a
statement \'new line\' or if canStartExpression is true (indicating an
argument expression which follows a phrasal verb), the accumulation is
ended immediately.

If a sequence of identifiers constitutes a prefix in the SigTrie DFA,
then the parser chooses the branch for a call by the phrase; otherwise,
it tries to resolve a sequence as a space separated variable identifier.

This deterministic algorithm for creating boundaries ensures no
ambiguous grammar and no speculative backtracking with multi-word
variable names and natural phrasal subroutines, even when used in the
same lexical scope.

Once the formal lexical taxonomy and the non-context-free productions of
EBNF and the disambiguation rules of the phrasal productions are well
specified, the details of the physical engineering of each compiler and
virtual machine subsystem follow, starting with the zero-allocation
lexical scanner in Section 3.5.

## Subsystem Design 1: Zero-Allocation Lexical Scanner

### Sliding-Window Cursor Model and Token Extraction

The lexical scanner is designed to be a high throughput deterministic
finite state machine (FSM) with a **zero-allocation invariant**. Lexical
analyzers in traditional language front-ends often create strings on the
heap or dynamic objects of tokens for each lexeme found. This leads to a
large amount of memory fragmentation, poor CPU locality and puts
unnecessary pressure on garbage collection. *MOON* does not require any
overhead whatsoever: it is based on a dual-pointer sliding window that
works directly on the immutable and contiguous source code buffer in
memory.

The scanner state is represented by an 8-tuple automaton formally:

$$\text{Scanner=}\langle S_{\text{start}},S_{\text{current}},\text{line},\text{column},\text{prevColumn},\text{interpolationDepth},\text{multilineDepth},\text{preserveComments}\rangle$$

Next, the cursor pointer $S_{\text{start}}$ positions the first
character of the currently being evaluated lexeme, and
$S_{\text{current}}$ advances through the stream of characters one by
one. Lexical tokens are returned by value as lightweight, zero
allocation descriptor records:

$$\text{Token=}\langle\text{Type},\text{Offset},\text{Length},\text{Line},\text{Column}\rangle$$

Because $\text{Offset}$ points directly into the original source buffer
and $\text{Length}$ defines the exact slice extent
($S_{\text{current}} - S_{\text{start}}$), the scanner performs zero
dynamic memory allocations during the entire lexical analysis phase.
Line and column coordinates are tracked incrementally using 1-based
indexing: encountering a newline character (`\n`) increments the `line`
counter and resets `column` to `1`, while all other character
transitions advance `column` by one. If an invalid or unmappable
character sequence is detected, the scanner emits a synthetic error
token containing a reference to a static error description string,
ensuring unified error reporting across all compiler pipelines.

The scanner only makes one static memory allocation to a string buffer
for the source itself and has no dynamic memory allocations in the
lexical analysis phase since $\text{Offset}$ points directly into the
original source buffer and $\text{Length}$ defines the exact slice
extent ($S_{\text{current}} - S_{\text{start}}$). Line and column
coordinates are incremented as follows: The index for the line number is
increased by 1 on a line break character (\'\\n\'); otherwise, the index
for the column number is increased by 1. An invalid or unmappable
character sequence is only reported by emitting a synthetic error token
which includes a reference to a static error description string, so that
all compiler pipelines report errors in a consistent way.

![[]{#_Toc238667525 .anchor}Figure 3 Lexical Scanner Finite State
Machine (FSM) Transition
Diagram](./images/media/image3.png){width="6.492361111111111in"
height="5.902777777777778in"}

Figure 3 illustrates the core dispatch cycle of the scanner's token
extraction engine. The transition logic proceeds through deterministic
stages:

1.  *Whitespace Elimination*: The lookahead is spent quickly skipping
    spaces, tabs (/\\t/) and carriage returns (/\\r/). Complete
    expressions that are followed by a newline character (\\n) keep the
    newline character as a syntactically significant statement
    separator; otherwise, the newline character is omitted when it would
    otherwise be redundant.

2.  *Comment State Intercept*: Encountering a hash character (`#`)
    diverts execution into the specialized comment sub-automaton.

3.  *Numeric Literal Branching* (`SCAN_NUMBER`): Eats sequences of
    digits (0-9) that are adjacent. If the trailing period is followed
    immediately by a digit, the scanner will eat it and will skip the
    fractional part of the number; if it\'s followed by non-digits or
    range keywords (to), then the period won\'t be consumed, thus
    avoiding collisions with property access operators or range
    delimiters.

4.  *Identifier and Keyword Classification* (`SCAN_IDENT`): Accepts
    alphanumeric characters and underlines \[a-zA-Z0-9\_\]. The scanner
    then determines the behavior of the language keywords (such as
    '*let', 'set', 'if', 'while', 'type', 'end', 'as'*) by using an
    unrolled prefix tree, with the standard identifier behavior for
    user-defined symbols.

5.  *String Literal Branching* (`SCAN_STRING`): Handles standard
    double-quoted strings, *MOON*'s triple-quoted multiline text blocks
    (`'''`), and embedded interpolation string expressions.

### Indentation-Aware Multiline Comment State Machine (`##`)

*MOON* has a special syntactic feature with comments that doesn\'t
demand explicit closing delimiters (like C-style /\* .. \*/) . Multiline
documentation and comment blocks can be made using indentation. This
design is similar to the natural structure of human writing without
common nesting syntax errors.

The scanner uses a special finite state machine to distinguish between
single-line annotations and indented comment suites:

- *Single-Line Comments* (`#`): If one \# is seen (not immediately
  followed by another #), the scanner skips to the next one until it
  reaches the end-of-file sentinel (\\0) or a newline character (\\n).
  The newline character is preserved so that the boundaries of the
  statements are maintained.

- *Indentation-Aware Block Comments* (`##`): Once the scanner identifies
  the double-hash sequence (##), the state machine for tracking the
  indentation is activated:

  - The scanner will scan through the text of the first line, and will
    skip any other text on the same line until it encounters a newline
    (\\n).

  - The scanner stores the base indentation column $C_{\text{base}}$ of
    the line that follows the \## directive when it comes across the
    newline.

  - The scanner will check the whitespace at the beginning of each other
    line.

$$\text{Indent}(L)\text{=}\sum_{c \in \text{Prefix}(L)}^{}\left\{ \begin{matrix}
1 & \text{if}c\text{=space} \\
4 & \text{if}c\text{=tab}
\end{matrix} \right.\ $$

- If $\text{Indent}(L) \geq C_{\text{base}}$, it is considered to be
  part of the comment.

- As soon as a line has an indentation strictly smaller than the base
  indentation ($\text{Indent}(L)\text{<}C_{\text{base}}$), the state
  machine performs an atomic backtracking operation: the cursor moves
  back to the first line of the line being processed, the multiline
  comment state is exited (and the current line becomes a line in
  standard comment state), and standard token scanning proceeds without
  interruption.

The scanner comes with a comment preservation mode for tooling
integration. In normal compiler mode, comments will be compiled
silently; in Language Server Protocol (LSP) daemon mode, the compiler
will output discrete comment tokens and support syntax highlighting in
IDEs and extracting of docstrings.

### Context-Sensitive String Interpolation Token Balancing

In *MOON* strings are interpolated as a first-class language primitive,
for example, \"The velocity is \`speed \* 1.5\`m/s.\". The lexical
scanner performs a context-sensitive balance tracking mechanism because
the code within the backticks can be any *MOON* code, even secondary
nested interpolated strings or more nested arithmetic, function calls or
collection literals.

Instead of sending a single string token with an \"interpolated\" tag
and rely on an ad hoc parser for interpolated string parsing, the
scanner breaks the interpolated string into a mix of different kind of
tokens:

- `TOKEN_STRING_OPEN`: When the opening-quote character is used to start
  a string that contains a backtick (\`). The token is used for a text
  between the opening quote and the opening backtick (\`).

- `TOKEN_STRING_MIDDLE`: When the interpolated expression finishes
  closing (at the closing backtick), and there is another interpolated
  expression in the rest of the text after that, it is emitted
  afterwards.

- `TOKEN_STRING_CLOSE`: This is emitted from the last closing backtick
  to the terminating double-quote (\").

- `TOKEN_STRING`: For regular string literals that are free of unescaped
  string interpolation backticks.

An internal counter, $\text{interpolationDepth}$ controls the
interpolation state. If opening backtick is found within string, then
the token returned by the scanner is a string segment token, and
$\text{interpolationDepth}$ is incremented. The parser is returned to
Pratt, which uses the full grammar to parse the expression within the
brackets. It calls the scanner when the parser sees the closing backtick
to start searching for strings again. If $\text{interpolationDepth>}0$,
it will return to eating from the next character after the backtick.

*MOON* also has support for triple-single-quote multiline verbatim
strings (\'\'\'). The scanner will keep a special flag to avoid
premature end of the string due to inner double quote or unescaped
newlines, so that formatted text blocks and embedded templates can be
multi-line without escaping the newlines.

## Subsystem Design 2: SigTrie-Guided Pratt Parser and AST Construction

### Pratt Binding Power Table and Dispatch Rules

The *MOON* compiler\'s syntactic analyzer is realized by an extended
Top-Down Operator Precedence (Pratt) Parser. Initially introduced by
Vaughan Pratt in 1973, Pratt parsing elegantly supports complex operator
grammars, both associativity and precedence being arbitrary, without any
grammar bloat, proliferation of non-terminals, or any overhead of deep
recursion as compared with a classical recursive descent parser.

A static dispatch table of grammatical parselets is used to coordinate
expression analysis by the parser. Each type of token corresponds to:

1.  A Prefix Parselet (Null Denotation, $\text{nud}$): Processes tokens
    that are at the start of an expression without a previous left-hand
    operand (literals, unary operators and grouping symbols).

2.  An Infix Parselet (Left Denotation, $\text{led}$): A parselet that
    captures tokens that fall between or after expressions, which input
    operand is an already evaluated expression (e.g. binary arithmetic,
    comparison operators, property accessors).

3.  A Numeric Binding Power that specifies the precedence of the
    operator with respect to adjacent sub-expressions.

The full precedence hierarchy for *MOON* is shown in Table 5:

  -----------------------------------------------------------------------------
  Precedence Level   Numeric   Associativity   Operators & Grammatical
                                               Constructs
  ------------------ --------- --------------- --------------------------------
  PREC_NONE          0         None            Statement boundaries, delimiters

  PREC_RANGE         1         Left            to, by (ranges and slicing)

  PREC_OR            2         Left            Or

  PREC_AND           3         Left            And

  PREC_COMPARISON    4         Left            =, !=, \<=, \<, \>, \>=, is, is
                                               not

  PREC_TERM          5         Left            +, -

  PREC_FACTOR        6         Left            \*, /, mod

  PREC_CAST          7         Left            as (Type Casting)

  PREC_UNARY         8         Right           not, -(unary negation)

  PREC_PHRASE        9         Left            Infix Phrasal Signature Segments

  PREC_CALL          10        Left            . or \[\] (subscript), 's
                                               (property)

  PREC_PRIMARY       11        None            Literals, Identifiers, Groupings
                                               ()
  -----------------------------------------------------------------------------

  : []{#_Toc238667471 .anchor}Table 5 Pratt Operator Precedence Binding
  Power Hierarchy

The algorithm that is the engine of the core parsing is a
precedence-constrained one:

1.  Prefix Step: The current token is eaten and its prefix parselet
    ($\text{nud}$) is used. If the token isn\'t the prefix of any of the
    existing parselets, a syntax error is thrown. The prefix parselet
    executes, building the left-hand subtree ($E_{\text{left}}$) first.

2.  Infix Invariant Loop: The parser reads the precedence of the next
    token in the stream. As long as the binding power of the next token
    is greater than the current minimum binding power constraint
    ($\text{Precedence}(\text{peek}()) \geq \text{precedence}$), the
    parser continues and applies the infix parselet ($\text{led}$)
    passing $E_{\text{left}}$ as an input parameter; it is bound to a
    higher-level AST node.

3.  Associativity Encoding: Left associative operators (+, -, \* , /)
    have a binding strength of $\text{precedence+}1$ and they recurse
    tightly left-to-right. Right-associative operators (unary *not* or
    unary -) are allowed to be nested on the right with .

### The Signature Trie (SigTrie) Finite State Automaton

*MOON* presents the Signature Prefix Trie (SigTrie) data structure to
overcome the combinatorial grammar explosion and ambiguous lookahead
deadlock problems when implementing natural language, multi-word phrasal
subroutines. The SigTrie stores a deterministic finite automaton for
each registered multi-word subroutine as an explicit deterministic
finite automaton over the alphabet:

$$\Sigma\text{=Structural Keywords} \cup \{\text{Positional Parameter Slots}\}$$

A SigTrie state node contains:

- Node Classification: Recognizes structural keywords (such as 'split',
  'by') as distinct from argument slots in expressions (such as '\$1',
  ('\$1', '\$2')).

- Segment Identifier Hash: 32-bit FNV1a hash of structural keyword
  segment for transitions to child branches.

- Terminal Classification: If the node is the end of a valid \"phrasal\"
  signature, the mangled subroutine identifier is stored here (the
  canonical form) together with the number of parameters.

- Child Transitions: Dynamic array of outgoing transition edges.

The signature string (e.g. split\$1by\$1) is tokenized and added to the
global root SigTrie: during the bootstrap phase of the compiler, and at
every call to a subroutine definition, as it is being parsed.

- A concrete word or keyword will create a structural keyword edge for
  the material.

- A parameter placeholder (\$1 or (\$1, \$2)) results in an argument
  slot edge.

- The end node of the phrase is called a terminal node and contains the
  canonical mangled name identifier (split\$1by\$1) and the sum of the
  arity of all the expected parameters of the phrase.

![[]{#_Toc238667526 .anchor}Figure 4 SigTrie Deterministic Automaton for
Multi-Word Phrasal
Signatures](./images/media/image4.png){width="2.0599081364829397in"
height="7.537655293088364in"}

The traversal of the SigTrie can be used to interleave the structural
matching of keywords with recursive parsing of expressions, while using
only linear space $L$ and time $O(L)$ for the parsing (see Figure 4),
and no exponential amount of backtracking.

### Signature Mangling and Expression Boundary Guards

One of the key engineering problems we have to address in natural-syntax
language design is how to distinguish between multi-word identifiers
(total score) and phrasal function calls (calculate total score with
bonus). *MOON* normally does this deterministically with Signature
Mangling and Expression Boundary Guards.

*Signature Mangling Specification*

All subroutine declarations are mangled in a deterministic way to make
the names able to be read by a human and to match the symbol tables in
the virtual machine:

Keyword boundaries are denoted by `#word`.

Positional parameter slots are denoted by
\$*k*`, where ``k`` indicates the parameter arity of that slot.`

`Example:` remove (\$1) from (\$1) at (\$1) becomes
`$`remove\$1from\$1at\$1

`Example:` draw circle at (\$1, \$2) radius \$1 becomes
`$`draw#circle#at\$2radius\$1

*Expression Boundary Guard Algorithm*

If the Pratt parser receives an identifier $W_{0}$ at PREC_PRIMARY, it
looks up the identifier in the SigTrie root. If there is an active path
then the parser switches to speculative trie traversal:

1.  Argument Speculation: Typically, if the next edge of the Trie is an
    argument node, the parser must then decide whether to complete the
    argument, or if the next tokens are a valid sub-expression or some
    other statement boundary.

2.  Boundary Lookahead (`canStartExpression`): The parser looks at the
    lookahead token, and checks it against a hard-coded set of
    delimiters:

$$\text{peek}() \notin \{\text{TOKEN\_COMMA},\text{TOKEN\_COLON},\text{TOKEN\_NEWLINE},\text{TOKEN\_EOF},$$

$$\text{TOKEN\_RIGHT\_PAREN},\text{TOKEN\_RIGHT\_BRACKET},\text{TOKEN\_RIGHT\_BRACE}\}$$

3.  Fallback Resolution: The lookahead token fails the boundary guard,
    or a required structural keyword is not present in the stream, the
    speculative Trie walk stops as soon as it fails. The parser can then
    go back to the checkpoint before $W_{0}$ and safely subtract $W_{0}$
    from it as a local/global variable identifier.

4.  AST Synthesis: Once the Trie traversal gets to a terminal node, the
    parser will package up all the argument sub-trees into an atomic
    phrasal invocation AST node.

### Dynamic Overload Resolution and Specificity Scoring

*MOON* natively supports multiple dispatch overloading of dispatch
functions, so that the developer can provide a specialized version of
the dispatch function for different argument types, and the same
dispatch function signature. The *MOON* is dynamically typed and
overload dispatch is done at runtime based on the Type Specificity
Scoring Algorithm.

If a runtime argument value $(v_{1},v_{2},\ldots,v_{n})$ is supplied for
the invocation of a phrasal subroutine, then the virtual machine looks
up the mangled signature in the multi-function container. Each candidate
method overload $M_{k}$ has an aggregate specificity score:

$$S(M_{k})\text{=}\sum_{i\text{=}1}^{n}\text{Score}(M_{k,i},v_{i})$$

For each of the individual parameters, the scoring is all or nothing,
with the score for each parameter in the hierarchy defined as in Table
6.

  -----------------------------------------------------------------------
  Parameter Type          Match Score             Verification Rule &
  Constraint                                      Semantics
  ----------------------- ----------------------- -----------------------
  Exact Blueprint / Type  +20 Points              Runtime type matches
                                                  constraint exactly

  Union Type (A \| B \|   +(15 -- N) Pts          Matches one of N union
  C)                                              types (fewer is more)

  Universal Primitive     +1 Point                Matches any value type
  (Any)                                           (fallback wildcard)

  Type Incompatible       -Infinity               Overload rejected
                                                  immediately (score = 0)
  -----------------------------------------------------------------------

  : []{#_Toc238667472 .anchor}Table 6 Multiple Dispatch Type Specificity
  Scoring Matrix

The overload selection rule is stated mathematically as:

$$M^{\text{*}}\text{=}\arg\max_{M_{k}}S(M_{k})\text{subject to}S(M^{\text{*}})\text{>}0$$

If both different candidate overloads return the same maximum score
($S(M_{a})\text{=}S(M_{b})\text{=}S_{\max}$) then the dispatch engine
throws an *AmbiguousDispatchError* and the programmer is left with
different type signatures in front of him and must use the as operator
to do the cast.

### Abstract Syntax Tree (AST) Data Hierarchy

The results of the syntactic analysis step are a strongly typed
*Abstract Syntax Tree (AST)*. This AST is represented as a tagged union
hierarchy of 38 different node types:

- Literals & Identifiers: Numeric literals, string literals, Boolean/nil
  literals, and variable bindings.

- Operators & Expressions: Binary arithmetic, unary operations, logical
  operations, grouping expressions, string interpolations, type casts
  (`as`), ranges, and chained comparisons.

- Collections: Dynamic list literals, dictionary key-value literals,
  property accessors, subscript lookups, and range slices.

- Statements & Mutations: Variable declarations (`let`), reassignments
  (`set`), in-place modifications (`update`, `add to`), expression
  statements, and block scopes.

- Control Flow: Conditional branches (`if`, `unless`), iterative loops
  (`while`, `until`, `for`), collection comprehensions, element filters
  (`keep`), loop exits (`break`, `skip`), and subroutine exits (`give`,
  `quit`, `return`).

- Subroutines & Types: Function declarations, phrasal calls, method
  invocations, type blueprint declarations, blueprint instantiations,
  union types, and module imports.

Every AST node encapsulates:

1.  A Type Classification Tag: Identifies the concrete grammatical
    variant.

2.  Source Coordinates: Line and column offsets for precise runtime
    stack traces and LSP telemetry.

3.  Parent Linkage: An internal pointer to parent AST node, for support
    of contextual transformations (including pronoun resolution and
    validation of break/continue).

4.  Variant Payloads: Statement lists or function argument expressions
    of child sub-trees and dynamic arrays. All AST nodes are allocated
    and deallocated from a memory pool that is tracked by an arena,
    which allows for quick allocation and safe bulk deallocation.

## Subsystem Design 3: Bytecode Generation and AST-to-Bytecode Compiler

### Bytecode Instruction Set Architecture (ISA) Specification

The *MOON* code generator walks down the AST and spits out a linear
stream of compact virtual machine instructions wrapped into a
compilation unit (a bytecode Chunk). A bytecode chunk is a collection
of:

1.  Instruction Bytecode Buffer: A contiguous array of 8-bit opcodes and
    variable-length operands.

2.  Source Coordinate Map: Line-number debug tables mapping every
    emitted instruction back to its original source line.

3.  Constant Pool Table: A dynamic array of 64-bit values (numeric
    literals, string objects, and nested function descriptors)
    referenced by instruction operands.

4.  Inline Cache Array: Call-site cache entries for accelerated property
    and method dispatch.

The *MOON* Virtual Machine Instruction Set Architecture comprises 61
distinct opcodes (detailed in Appendix B), categorized into functional
families:

- Literal & Constant Loaders: `OP_CONSTANT` (8-bit index),
  `OP_CONSTANT_16` (16-bit wide index), `OP_NIL`, `OP_TRUE`, `OP_FALSE`,
  `OP_NUMBER`.

- Stack & Register Management: `OP_POP`, `OP_POPN`.

- Variable Scoping: `OP_DEFINE_GLOBAL`, `OP_GET_GLOBAL`,
  `OP_SET_GLOBAL`, `OP_GET_LOCAL`, `OP_SET_LOCAL`, `OP_RESOLVE_SCOPES`.

- Arithmetic & Bitwise Operations: `OP_ADD`, `OP_SUBTRACT`,
  `OP_MULTIPLY`, `OP_DIVIDE`, `OP_MODULO`, `OP_NEGATE`.

- Relational & Logic Comparisons: `OP_EQUAL`, `OP_NOT_EQUAL`,
  `OP_GREATER`, `OP_GREATER_EQUAL`, `OP_LESS`, `OP_LESS_EQUAL`,
  `OP_NOT`.

- Branching & Control Flow: `OP_JUMP`, `OP_JUMP_IF_FALSE`,
  `OP_JUMP_IF_TRUE`, `OP_LOOP`, `OP_BREAK`, `OP_RETURN`.

- Collection Primitives: `OP_BUILD_LIST`, `OP_BUILD_DICT`,
  `OP_GET_SUBSCRIPT`, `OP_SET_SUBSCRIPT`, `OP_BUILD_RANGE`, `OP_SLICE`.

- Subroutine & Object Invocations: `OP_CALL`, `OP_INVOKE`,
  `OP_CALL_PHRASAL`, `OP_TYPE_BLUEPRINT`, `OP_INSTANTIATE`, `OP_CAST`.

- Sticky Subject & Pronoun Operations: `OP_PUSH_STICKY`,
  `OP_SET_STICKY`, `OP_LOAD_STICKY`, `OP_POP_STICKY`.

### Scope Management, Local Symbol Resolution, and Jump Patching

A one-pass state machine is used by the compiler to manage variable
lifetime based on lexical scope depth, local symbol tables.

*Lexical Scope Resolution*

If a variable identifier is found, the compiler looks for it in the
reverse lexical order of the variable locations within the scope of the
current block, that is, innermost block outwards to the function root.
If it is present, the compiler outputs OP_GET_LOCAL or OP_SET_LOCAL
having the local stack slot index as its argument, which will cause an
immediate read or write on the stack. If it is not in the local table it
is assumed to be a global variable at module level, and the
OP_GET_GLOBAL is emitted with the constant pool string index.

*Two-Pass Jump Backpatching*

The compiler has no way of knowing where the forward jump (such as the
end of an if block or exit from the while loop) goes until the inner
block is completed, so the compiler uses relative jump backpatching.

1.  The compiler will write a 16-bit offset (0xFFFF) in place when it
    needs to emit a conditional branch (OP_JUMP_IF_FALSE), and the
    offset of the generated bytecodes will be stored in
    $P_{\text{jump}}\text{=chunk.count} - 2$.

2.  The inner block body is compiled by the compiler.

3.  At the end of the block, the compiler works out the precise distance
    to jump:

$$\Delta_{\text{jump}}\text{=chunk.count} - P_{\text{jump}} - 2$$

4.  If $\Delta_{\text{jump}}\text{>}65535$, then a compilation error is
    thrown ("Too much code to jump over"). Otherwise, the 16-bit offset
    is directly placed in instruction stream in big-endian byte order..

### Ghost Frames and Scope Sliding in Comprehensions

Collection comprehensions in *MOON* (e.g., \[for each item in inventory
if item.level \> 10 keep item.name\]) do not require a whole function
call frame activation record to be allocated for iteration cycles. The
compiler uses Ghost Stack Frames to keep iteration variables from
spilling to the scope that contains the for statement:

1.  The compiler creates an empty list or dictionary object, inserting
    it at the top of the evaluation stack $S_{\text{dest}}$, at
    comprehension entry.

2.  The compiler adds one to its own scope depth and binds the iterator
    variable of a loop (item) to slot $S_{\text{dest}}\text{+}1$.

3.  The iteration loop prints the OP_FOR_ITER, which will check the
    sequence and push the next element onto the stack, or go to loop
    termination if it is empty.

4.  If the keep expression evaluates, the compiler will output
    OP_KEEP_LIST (or OP_KEEP_DICT), which will append the value on top
    of the stack directly to the collection at slot $S_{\text{dest}}$,
    and will automatically remove the temporary value.

5.  At the end of the comprehension, the compiler outputs OP_POP_N to
    remove the iterator slot in the evaluation stack, but keep the value
    of the comprehension on top of the evaluation stack.

### Sticky Subject Comparison Chaining and Implicit Pronouns

*MOON* has Chained Inequality Comparisons to offer expressive logical
and natural syntax:

let score be 85\
if 80 \< score \< 100: \# 81 to 99\
show \"Grade: B\"\
end\
\
update score + 5 if score \< 95

*Chained Comparisons (*`NODE_CHAIN`*)*

The naive approach to chained expressions such as 1 \< x \<= 10 in
conventional compilers is to duplicate the intermediate AST expression,
which can cause serious bugs if the operand in the range test has side
effects, e.g. 1 \< computeNext() \<= 10 or to add the complicated
control flow. *MOON* is able to overcome this by using the dedicated
**Sticky Subject Stack** of the Virtual Machine:

- The compiler will generate OP_PUSH_STICKY when checking the score of
  the intermediate operand, which will store the score of the operand
  directly into the sticky register.

- The first relation *score \> 80* is evaluated. If it returns false,
  the execution will be short-circuited.

- If true, the compiler emits OP_LOAD_STICKY, and the operand is
  re-loaded to the top of the operand stack in $O(1)$ time, but not
  re-evaluated, and then proceeds to compute score \< 100.

- When finished, OP_POP_STICKY re-stores the previous sticky register
  context.

## Subsystem Design 4: The Direct-Threaded Virtual Machine

### NaN-Boxed Value Representation and Object Memory Model

The virtual machine core is designed to support a high-performance value
representation, the 64-bit IEEE 754 NaN-boxing representation. The IEEE
754 standard double-precision floating-point number uses a 64-bit word,
which is divided into:

$$\text{Bit 63: Sign Bit}(s)\text{|Bits 62–52: Exponent}(e)\text{|Bits 51–0: Mantissa/Fraction}(m)$$

A Quiet NaN (QNaN) will be one when all 11 exponents bits are equal to 1
and the most significant fraction bit (bit 51) is also 1.

$$\text{QNAN=0x7ffc000000000000}$$

Standard mathematical results never return quiet NaN values having the
lower 50 bits set, so the lower 50 bits, along with the sign bit (bit
63), form an ideal, zero-cost envelope for pointer and immediate
singleton values.

![[]{#_Toc238667527 .anchor}Figure 5 64-Bit IEEE 754 NaN-Boxing Memory
Encoding Scheme](./images/media/image6.svg){width="6.5in"
height="1.8055555555555556in"}

The 64-bit space is divided into distinct categories by *MOON* as shown
in Figure 5:

- Floating-Point Numbers: Any 64-bit word with
  $(v\text{\&QNAN}) \neq \text{QNAN}$. Numbers are loaded, computed and
  stored with no overhead of unboxing in the floating-point register.

- Immediate Singletons: Set the QNaN bits, and enable the low 3 tag
  bits:

  - `NIL_VAL`: $\text{QNAN|TAG\_NIL}$ (`0x7ffc000000000001`)

  - `FALSE_VAL`: $\text{QNAN|TAG\_FALSE}$ (`0x7ffc000000000002`)

  - `TRUE_VAL`: $\text{QNAN|TAG\_TRUE}$ (`0x7ffc000000000003`)

  - `EMPTY_VAL`: $\text{QNAN|TAG\_EMPTY}$ (`0x7ffc000000000004` ---
    internal hash table empty sentinel)

  - `TOMB_VAL`: $\text{QNAN|TAG\_TOMB}$ (`0x7ffc000000000005` --- hash
    table tombstone sentinel)

- Heap Object Pointers: The sign bit and the QNaN mask are both set by
  pointers to dynamically allocated objects:

$$\text{OBJ\_VAL}(ptr)\text{=SIGN\_BIT|QNAN|}(\text{uintptr\_t})(ptr)$$

$$\text{AS\_OBJ}(v)\text{=}(\text{Obj*})(\text{uintptr\_t})((v)\text{\&} \sim (\text{SIGN\_BIT|QNAN}))$$

It is used to ensure that every heap pointer is the correct size on
architectures with 48-bit user-space virtual memory addresses (such as
standard x86-64 and ARM64 architectures).

### Activation Records, Call Frames, and Evaluation Stack Invariants

The virtual machine execution state is controlled by 2 coordinated
stacks:

1.  Operand Evaluation Stack: A contiguous array of 64-bit value slots:

$$\text{STACK\_MAX=FRAMES\_MAX} \times 256\text{=}32,768 \times 256\text{=}8,388,608\text{slots}$$

2.  Call Frame Stack: An array of activation records supporting up to
    $\text{FRAMES\_MAX=}32,768$ nested call depths.

Each activation record encapsulates:

- Function Reference: The function object currently executing.

- Instruction Pointer: The active bytecode cursor within the function
  chunk.

- Stack Window Anchor: Pointer to the base of the frame's local variable
  window on the operand stack.

- Module Namespace: Pointer to the enclosing module's global symbol
  table.

- Sticky Subject Register: Active sticky pronoun evaluation registers
  for the current frame.

*Execution Stack Invariants*

- When function $F$ is called with $k$ arguments, the arguments are
  stored contiguously on top of the evaluation stack.

- The VM creates a new Call Frame having local window anchors to
  ($\text{stackTop} - k - 1$).

- Local variable slot 0 inside the callee is the self-reference slot for
  the function, (closure binding) and slots 1 to ($k$) are the
  individual parameter slots ($p_{1},\ldots,p_{k}$).

- Upon executing `OP_RETURN`, the callee's return value replaces the
  function slot at the frame base, $\text{stackTop}$ is reset to the
  frame base plus one, and the instruction pointer resumes from the
  caller's saved instruction address. When OP_RETURN is executed, the
  value of the function slot at the frame base is replaced by the
  callee\'s return value, $\text{stackTop}$ is reset to frame base + 1,
  and the instruction pointer returns to the caller\'s saved instruction
  address.

### Direct-Threaded Execution Loop and Computed GOTO Tables

In order to maximize instruction dispatch throughput, the core of the
virtual machine bypasses a traditional `switch-case` interpreter loops
in favor of Direct-Threaded Code Dispatch using computed `goto` address
tables.

![[]{#_Toc238667528 .anchor}Figure 6 Instruction Dispatch Comparison:
Switch-Case vs Direct-Threaded Computed
GOTO](./images/media/image7.png){width="6.492361111111111in"
height="3.9256944444444444in"}

As shown in Figure 6, all of the opcode transitions are united at a
single central branch instruction in traditional switch-case dispatch.
The host CPU\'s Branch Target Buffer (BTB) is forced into severe branch
misprediction thrashing as the opcodes change randomly at one
instruction address.

*MOON* has a static dispatch table, with the direct label addresses of
all 61 opcode handlers. Each opcode handler ends with an indirect jump
to the next opcode handler address, as well as a fetch of the next
instruction byte. This means that the CPU hardware branch predictor
keeps separate branch history registers per opcode transition, e.g. that
OP_ADD is often followed by OP_SET_LOCAL, which decreases branch
mispredictions by up to 35% in dense execution loops.

### Inline Call-Site Polymorphic Caching

A major overhead associated with dynamically typed language invocations
is repeated runtime method table lookups for both method invocation and
phrasal function calls. *MOON* handles this by introducing Inline
Call-Site Caching (IC), at every OP_INVOKE bytecode site.

A record of the block with the call-site is stored in each chunk of call
sites, along with such a record that tracks:

- Cached Receiver Blueprint: Pointer to the type blueprint observed
  during previous invocations.

- Cached Method Reference: Resolved callable value corresponding to the
  cached type.

- Hit Counter: Execution frequency metric for optimization heuristics.

When `OP_INVOKE` executes:

1.  Fast-Path Probe: The VM will compare the receiver object\'s
    blueprint to one that has been cached. If it is identical (cache
    hit) the VM will immediately dispatch to the cached method without
    performing any probing through the hash table.

2.  Slow-Path Resolution: If it fails to find it in the cache (or on the
    first call), the VM uses open addressing to look in the method table
    of the blueprint. Once it has solved the method, the VM stores the
    blueprint and method pointer of the receiver in the cache record of
    the call site and increases the count of hits at the call site.

3.  A call site with polymorphic behavior (more than one distinct
    blueprint for its receiver) results in the engine reverting to
    standard dynamic dispatch, while maintaining the stability of the
    caches.

### Open-Addressing Hash Tables and String Interning

Every associative structure used by *MOON* (such as the global symbol
table, module namespaces, dictionary objects, and instance property
tables) is based on **Open-Addressing Hash Table with Linear Probing**.

*Hash Computation and Probing*

The string keys are all hashed using the 32-bit Fowler-Noll-Vo (FNV-1a)
algorithm:

$$\text{hash}_{0}\text{=}2166136261\text{|}\text{hash}_{i\text{+}1}\text{=}(\text{hash}_{i} \oplus \text{byte}) \times 16777619$$

When searching for key $K$, the probe index is initialized to
$i\text{=hash}(K)\text{\&}(\text{capacity} - 1)$. If slot $i$ is
occupied by a different key, the probe advances linearly
($i\text{=}(i\text{+}1)\text{\&}(\text{capacity} - 1)$) until the
matching key, an empty slot, or a tombstone sentinel is encountered.

The probe index is reset to
($i\text{=hash}(K)\text{\&}(\text{capacity} - 1)$) when searching for
key $K$. If the key found at the slotdiffers from the key being searched
for, then the probe continues in a linear fashion
$i\text{=}(i\text{+}1)\text{\&}(\text{capacity} - 1)$ until it
encounters a tombstone sentinel or an empty slot or it finds the key
that being searched for.

*Load Factor and Tombstone Recycling*

The maximum load factor for tables is ($\alpha_{\max}\text{=}0.75$). If
more than $0.75 \times \text{capacity}$ entries are inserted into the
array, it is resized to twice its current size
($\text{capacity} \times 2$), all entries are re-hashed, and tombstones
are removed.

*String Deduplication (Interning)*

The VM maintains a global weak hash set of unique strings. It always
accesses the intern pool when creating a string. If a string with the
same character sequence already exists, then the new string is discarded
and replaced with the pointer to the existing interned string. This
ensures that equality comparisons of strings ($s_{1}\text{=}s_{2}$)
become a single-cycle pointer equality comparisons.

*Floating-Point Epsilon Shield*

The IEEE 754 precision artifacts on floating-point numeric comparisons
are prevented by the epsilon shield on dictionary lookups and equality
testing:

$$\text{|}a - b\text{|<}10^{- 14} \Longrightarrow a \equiv b$$

## Subsystem Design 5: The Iterative Mark-and-Sweep Garbage Collector

### Root Set Identification and Compiler GC Shielding

*MOON* runtime contains an **Iterative Mark-and-Sweep Garbage
Collector**. The collector ensures that no dangling pointer and
unreferenced heap memory will be lost.

The collection cycle starts with the harvest of the **Root Set** of 9
different subsystems:

1.  VM Evaluation Stack: Pushes all 64-bit value operands on the top of
    the operand stack.

2.  Call Frame Stack: The active function descriptors and cached sticky
    subject registers across all currently active frames
    ($0 \leq i\text{<frameCount}$).

3.  Global Symbol Table: All symbols, keys and values registered in the
    current global namespace.

4.  Module Registry Table: All loaded module descriptors cached in the
    module registry.

5.  Native Type Blueprint Singletons: The 11 types that have been
    built-in (any, type, number, string, list, dict, bool, range,
    function, nil, module).

6.  Cached ASCII Characters: Previously allocated array of static 256
    strings that describe individual characters.

7.  Active Compiler Chain Shield: If the compiler is compiling code
    dynamically (such as in the REPL), the collector traverses the
    linked list of active compiler state machines and hides functions
    and constant pools in the middle of compilation from premature
    collection.

8.  Sequence Protection Stack: List and collection objects that are
    intermediate in the VM sequence stack.

9.  Sticky Subject Protection Stack: Sticky contexts for the evaluation
    of temporary pronouns.

### Non-Recursive Gray Stack Tracing Algorithm

Traversing the object reference graphs is done recursively in naive
garbage collector implementations. If the data structure is deeply
nested (linked list or a tree of 100,000 elements, etc.), however,
recursive tracing will use up all physical host C call stack space,
resulting in an irrecoverable segmentation fault.

For this, *MOON* adopts a non-recursive, iterative worklist based on the
use of an explicit heap-allocated **Gray Stack**:

The marking abstraction of the tri-color is as follows:

White: All objects allocated are initially White (uncycled at cycle
start).

Gray: Objects visited at the root, but whose referenced child objects
have not been run through yet. These are in the Gray Stack worklist.

Black: Completely explored objects with all their children reachable
that are marked.

The iterative traversal pops objects from the Gray Stack, marks all
referenced children (such as list elements, dictionary key-value pairs,
instance property tables, and function constant pools), pushes unvisited
children back onto the Gray Stack, and marks the parent object Black.
Crucially, resizing the Gray Stack during marking invokes direct system
memory resizing rather than the managed allocator, preventing recursive
garbage collection reentrancy.

### Intrusive Sweep Phase and Adaptive Heap Growth Heuristics

After reference tracing, the collection cycle performs weak table string
cleansing and an intrusive linked-list sweeping:

1.  Weak Table Cleansing: The collector checks the internal pool of
    strings. The pruning of the table removes any string that has been
    marked with false, and avoids making dead string references into
    dangling keys.

2.  Intrusive Sweep: The collector traverses the singly-linked list of
    objects:

    a.  The mark bit is set back to false (White) for surviving marked
        objects, to prepare for the next GC cycle.

    b.  Objects with no marks are unlinked from the object list, and are
        deallocated immediately.

3.  Adaptive Heap Growth: To try to optimize the balance between memory
    space and the frequency of GC operations, the collector updates
    dynamically the next GC threshold to trigger on the basis of the
    volume of the survived heap:

$$\text{nextGC=}max(\text{bytesAllocated} \times 2,1024 \times 1024)$$

The geometric scaling ensures that the programs that allocate memory
quickly are collected as quickly as they are, while small programs will
have a minimum working buffer of 1 MB, avoiding GC thrashing.

### Binary Rope Strings and Single-Character ASCII Interning

With high throughput text processing use of string concatenation (+)
avoids making immediate memory allocations, with **Binary String
Ropes**:

- The *MOON* string concatenation operation of $S_{1}$ and $S_{2}$ takes
  $O(1)$ time to allocate an internal binary rope node containing both
  left and right child nodes ($S_{1},S_{2}$).

- String buffer of contiguous ropes is only created lazily when it is
  needed by I/O routines or external standard library calls.

- The VM starts up with a fixed table of all 256 strings of length 1, to
  remove the overhead involved with allocating a string of one character
  on every iteration while reading the string character by character.
  Characters in the string can be accessed directly from this static
  pool, without allocating heap space.

![[]{#_Toc238667529 .anchor}Figure 7 Iterative Gray Stack Mark-and-Sweep
Worklist
Traversal](./images/media/image8.png){width="4.816666666666666in"
height="8.285409011373579in"}

## Subsystem Design 6: Dynamic Type System and Universal Casting

### Prototype-Free Type Blueprints and Instance Records

Unlike the typical prototype-chain inheritance models, *MOON* attempts
to cleanly and explicitly define Type Blueprints. It is the case in
prototype-based languages (like JavaScript), that if a property is not
found, it will be searched up an unbounded prototype delegation chain at
runtime, which is expensive.

In *MOON*, a blueprint is a record descriptor that can\'t change:

- Blueprint Descriptor (`ObjType`): Holds the type name, default
  arguments and the methods.

- Instance Record (`ObjInstance`): Contains a direct reference to the
  parent blueprint, and a hash table containing the concrete values for
  instance fields.

To get $O(1)$ property access and not have to traverse the property
delegation, the runtime sets the specified values into the instance\'s
fields table when the instance is created using the instantiate method
or the blueprint initializers like Student{name: \"Fikunayomi\",matric
no: 190805048}.

Dictionary-to-Blueprint Strict Hydration Algorithm

One of the key features of *MOON*\'s architecture is the ability to
serialize and deserialize data easily and seamlessly using the universal
as operator. Structured Type Blueprints can be directly loaded with
dynamic JSON payloads or dictionary records:

type Student:\
name is \"Unknown\",\
matric_no, \# without the 'is \<expr\>' initializer, it defaults to
nil.\
courses is \[\]\
end\
\
let raw_data be { name: \"Sewa\", matric no: 210805537, courses:
\[\"CSC523\", \"CSC522\"\] }\
let student be raw_data as Student

The hydration protocol has some requirements to maintain structural
integrity:

1.  Source Type Verification: Makes sure that the source value is a
    dictionary object.

2.  Default Population: Creates an instance record, and fills in all the
    non-method defaults from the target blueprint.

3.  Strict Key Conformance: The hydrator checks if the key exists on the
    target blueprint for each key-value pair in the dictionary. If there
    are irrelevant/unmapped keys in the dictionary, then the hydration
    fails with a descriptive StrictHydrationError, preventing silent
    property pollution.

4.  Field Assignment: Sets up equal and/or validated values to the
    instance fields table.

Table 7 summarizes the complete universal conversion matrix implemented
by the casting subsystem:

  -------------------------------------------------------------------------
  Source Type  Target Type  Transformation Semantics & Fallback Rules
  ------------ ------------ -----------------------------------------------
  String       Number       Parse IEEE float; fallback to 0.0 on malformed
                            format

  Number       String       Formats exact integer ("42") or floating point
                            ("3.14")

  Any          Boolean      Truthy evaluation (nil, "", 0 & false -\>
                            false; others true

  List         String       Comma delimited serialization("\[1, 2, 3\]")

  Dictionary   Blueprint    Strict property hydration and default filling

  String       List         Character split into single-character string
                            array

  Range        List         Unrolls range elements into a list
  -------------------------------------------------------------------------

  : []{#_Toc238667473 .anchor}Table 7 Universal Type Casting (as)
  Conversion Matrix

### 1-Based Bipolar Indexing and Step-Slicing Arithmetic

*MOON* makes all sequence primitives (Strings and Lists) follow 1-based
bipolar indexing to prevent off-by-ones errors.

*Subscript Translation Mapping*

If there are $N$ elements in a sequence, and a user index $i$, then:

$$\text{Internal Offset}(i,N)\text{=}\left\{ \begin{matrix}
i - 1 & \text{if}i\text{>}0(\text{1-Based Forward Indexing:}1 \leq i \leq N) \\
N\text{+}i & \text{if}i\text{<}0(\text{Negative Backward Indexing:} - N \leq i \leq - 1) \\
\text{Error} & \text{if}i\text{=}0\text{or|}i\text{|>}N
\end{matrix} \right.\ $$

An exception is thrown at run time if you try to access index 0, making
it clear that *MOON* sequences begin at index 1.

*Step Slicing Arithmetic*

Range subscripts (collection\[start to end by step\]) are bounds with
steps taken in a direction:

- Forward Slicing ($start \leq end,step\text{>}0$): Clamps
  $start\text{=}max(0,start - 1)$ and $end\text{=}min(N - 1,end - 1)$.
  Element count is calculated as
  $\lfloor(end - start)\text{/}step\rfloor\text{+}1$.

- Reversed Slicing ($start\text{>}end,step\text{>}0$): Traverses indices
  in reverse order from $start - 1$ down to $end - 1$ in increments of
  $step$, enabling idiomatic sequence reversals such as
  `text[-1 to 1 by 1]`.

## Subsystem Design 7: Native Standard Library Interface

### Declarative Native Binding Interface

*MOON* uses a declarative foreign function interface (FFI) bridge to
communicate with host operating system APIs and high-performance native
subroutines.

The native binding layer exposes a common calling convention: native
procedures get the number of arguments to call and a pointer to the
stack that contains all the arguments as contiguous stack elements, and
they return a boxed 64-bit value.

The registration subsystem processes declarative phrasal signatures,
adds the respective terminal nodes to the SigTrie automaton, wraps the
native function descriptors and registers them in the global symbol
table, thus making it possible to integrate seamless the functions of
interpreted code into native system libraries.

### Core, Math, String, List, and POSIX File I/O Modules

The standard library consists of 5 basic modules:

`Table 8: Standard Library Module Function Registrations`

+--------+-------------------------+-------------------------------------------+
| Module | Mangled Phrasal         | Operational Behaviour & Capabilities      |
|        | Signatures              |                                           |
+:=======+:========================+:==========================================+
| Core   | show&1                  | Formatted terminal stdout display with    |
|        |                         | newline                                   |
|        | ask\$1                  |                                           |
|        |                         | Reads interactive user stdin with prompt  |
|        | clock                   |                                           |
|        |                         | Returns wall-clock time spent since start |
|        | memory                  | of program                                |
|        |                         |                                           |
|        | gc                      | Returns dictionary of heap allocation     |
|        |                         | metrics                                   |
|        | length#of\$1            |                                           |
|        |                         | Triggers manual GC cycle; returns number  |
|        |                         | of bytes freed                            |
|        |                         |                                           |
|        |                         | Returns element count of List, Dict or    |
|        |                         | String                                    |
+--------+-------------------------+-------------------------------------------+
| Math   | sin\$1                  | Trigonometric sine computation (radians)  |
|        |                         |                                           |
|        | cos\$1                  | Trigonometric cosine computation          |
|        |                         | (radians)                                 |
|        | square#root#of\$1       |                                           |
|        |                         | Square root with negative bounds          |
|        | \$1to#the\$1power       | protection                                |
|        |                         |                                           |
|        | floor#of\$1             | Exponentiation with base to the power of  |
|        |                         | exponent                                  |
|        | random#from\$1to\$1     |                                           |
|        |                         | Floor integer rounding                    |
|        |                         |                                           |
|        |                         | Uniform pseudo-random number in range     |
|        |                         | \[min, max\]                              |
+--------+-------------------------+-------------------------------------------+
| String | uppercase\$1            | Converts ASCII string characters to       |
|        |                         | uppercase                                 |
|        | lowercase\$1            |                                           |
|        |                         | Converts ASCII string characters to       |
|        | trim\$1                 | lowercase                                 |
|        |                         |                                           |
|        | split\$1by\$1           | Strips leading and trailing whitespace    |
|        |                         |                                           |
|        | reverse\$1              | Splits string by delimiter with UTF-8     |
|        |                         | support                                   |
|        |                         |                                           |
|        |                         | Reverses characters in string (UTF-8      |
|        |                         | aware)                                    |
+--------+-------------------------+-------------------------------------------+
| List   | reverse\$1              | Returns reversed copy of input list       |
|        |                         |                                           |
|        | join\$1with\$1          | Concatenates list elements using          |
|        |                         | delimiter                                 |
|        | pop#from\$1             |                                           |
|        |                         | Removes and returns last element of list  |
|        | shift#from\$1           |                                           |
|        |                         | Removes and returns first element of list |
|        | numbers#in\$1in#base\$1 | (memmove)                                 |
|        |                         |                                           |
|        | index#of\$1in\$1        | Horner's method of radix number parser    |
|        |                         |                                           |
|        |                         | Returns 1-based index of item in list     |
+--------+-------------------------+-------------------------------------------+
| POSIX  | read#file\$1            | Reads entire binary/text file into heap   |
|        |                         | string                                    |
|        | write\$1to\$1           |                                           |
|        |                         | Writes string buffer to file path         |
|        | append\$1to#file\$1     |                                           |
|        |                         | Appends string buffer to existing file    |
|        | file\$1exists           |                                           |
|        |                         | Returns Boolean existence check of file   |
|        |                         | path                                      |
+--------+-------------------------+-------------------------------------------+

*\*

*Module Highlights*

- Core: Supplies terminal I/O (show\$1, ask\$1), monotonic
  high-resolution timing (clock()) and inspection hooks for memory.

- Math: Implements common trig functions, a bounded random number
  generator (random number from \$1 to \$2), as well as numerical
  precautions like taking square roots of negative numbers and dividing
  by zero.

- String & List: Supports functional sequence operations such as
  delimiter splitting, array joining and Horner\'s method radix parsing
  of an arbitrary numeral system ($2 \leq \text{base} \leq 36$).

- POSIX File I/O: Introduces safe file streaming (buffered) and checks
  for file existence, with automatic closing of handles.

## Subsystem Design 8: Embedded Language Server Protocol (LSP) Daemon

### JSON-RPC 2.0 Transport and Protocol State Machine

The *MOON* execution runtime features a complete Language Server
Protocol (LSP) daemon to enable modern IDE integration in editors (like
visual studio code, NeoVim and Emacs). If the \--lsp flag is passed to
the runtime, it will switch it to a headless JSON-RPC 2.0 communication
server that communicates on the standard input and output.

![[]{#_Toc238667530 .anchor}Figure 8 Language Server Protocol (LSP)
JSON-RPC Request-Response
Lifecycle](./images/media/image9.png){width="5.222200349956255in"
height="5.75in"}

LSP daemon processes the message frames (see Figure 8), which are
preceded by the standard HTTP-style headers, Content-Length:
\<bytes\>\\r\\n\\r\\n. The protocol state machine provides services for:

- `initialize`: Supports server capabilities such as semantic tokens,
  hover provider, completion provider, go to definition, signature help
  and document formatting.

- `textDocument/didOpen` *&* `textDocument/didChange`: Saves the
  document buffer and initiates an incremental semantic analysis pass,
  sending out diagnostics on-the-fly through
  textDocument/publishDiagnostics.

- `textDocument/completion`: Asks for keyword, variable or phrasal
  snippet completions which are context-aware by asking the SigTrie and
  symbol table.

- `textDocument/hover`: Gets format for markdown type cards and
  docstring preview for the symbol under the cursor.

- `textDocument/definition`: Moves the editor cursor to the actual line
  and column of the declaration position of the selected symbol.

### Semantic Token Legend and Incremental Document Diagnostics

LSP daemon produces a high-fidelity semantic syntax highlighting (via
textDocument/semanticTokens/full). The engine performs two passes:

1.  Lexical Pass: Rapidly tokenizes core keywords, numbers, strings and
    comments.

2.  AST Pass: Extracts variable declarations, custom type blueprints,
    function names and phrasal keywords during a walk on the AST.

The tokens retrieved are grouped into 22 basic types of LSP tokens (see
Table 8):

  -------------------------------------------------------------------------
  Idx   Semantic Token    Grammatical Classification
  ----- ----------------- -------------------------------------------------
  00    Namespace         Module namespace identifiers

  01    Type              Native and blueprint type names

  02    Class             Blueprint class identifiers

  03    Enum              Enumeration names

  04    Interface         Interface declarations

  05    Struct            Record structures

  06    TypeParameter     Generic Type Parameters

  07    parameter         Function parameter variables

  08    Variable          Local and global identifiers

  09    Property          Blueprint instance properties

  10    enumMember        Enumeration member constants

  11    Event             Event identifiers

  12    Function          Phrasal subroutine roots and invocation words

  13    Method            Blueprint member methods

  14    Macro             Macro identifiers

  15    Keyword           Language Keywords (let, if, while, for, type,
                          etc.)

  16    Modifier          Declaration modifiers

  17    Comment           Single-line (#) and multiline(##) comments

  18    String            String literals and interpolated segment slices

  19    Number            Integer and floating-point literals

  20    Regexp            Regular expression patterns

  21    Operator          Arithmetic, comparisons and logical operators
  -------------------------------------------------------------------------

  : []{#_Toc238667474 .anchor}Table 8 Semantic Token Legend
  Classification for LSP Engine

The tokens are emitted top-to-bottom, left-to-right, deduplicated by
priority (AST tokens are making priority over lexical tokens) and using
LSP delta encoding ($5$-tuple:
$\Delta\text{line},\Delta\text{character},\text{length},\text{tokenType},\text{tokenModifiers}$).

### Hover Docstring Extraction and Levenshtein Typo Suggestion Oracle

If a developer calls for the hover information or if the developer hits
an ID the LSP engine launches intelligent developer-assist routines:

- Docstring Extractor: Back-scans from where the symbol is declared to
  collect leading \# and \## comment lines to render rich Markdown
  documentation cards in editor tool tip.

- Levenshtein Spellchecking Oracle: If an undefined variable reference
  is found, the "diagnostics" engine computes the edit distance between
  the misspelled token $s_{1}$ and all visible symbols $s_{2}$ that are
  in scope, using the Levenshtein edit distance:

$$\text{lev}(s_{1},s_{2})\text{=}\left\{ \begin{matrix}
\text{|}s_{1}\text{|} & \text{if|}s_{2}\text{|=}0, \\
\text{|}s_{2}\text{|} & \text{if|}s_{1}\text{|=}0, \\
\text{lev}(\text{tail}(s_{1}),\text{tail}(s_{2})) & \text{if}s_{1}\lbrack 0\rbrack\text{=}s_{2}\lbrack 0\rbrack, \\
1\text{+}\min\left\{ \begin{matrix}
\text{lev}(\text{tail}(s_{1}),s_{2}) \\
\text{lev}(s_{1},\text{tail}(s_{2})) \\
\text{lev}(\text{tail}(s_{1}),\text{tail}(s_{2}))
\end{matrix} \right.\  & \text{otherwise.}
\end{matrix} \right.\ $$

The calculation runs on a static stack allocated integer array, with no
dynamic memory allocation. When the diagnostic is run with an empathetic
fix hint, it raises an empathetic fix. Hint: Undefined variable
\'studnt\' Did you mean \'student\'? diagnostic. TODO: You should update
this error message.

## Subsystem Design 9: WebAssembly Compilation and Interactive Web IDE

### WebAssembly Compilation and Asyncify Fiber Architecture

The entire *MOON* compiler and virtual machine is compiled to
WebAssembly (WASM) to make it accessible to everyone, and to give people
an instant, zero-install interactive learning environment.

![[]{#_Toc238667531 .anchor}Figure 9 WebAssembly Browser IDE Pipeline
Architecture](./images/media/image10.png){width="6.492361111111111in"
height="7.955555555555556in"}

Exported runtime entry points provide the browser JavaScript host with
some of the fundamental compilation and execution hooks:

- Initialization of the engine and initializing of the standard library.

- Parsing and running scripts on a virtual machine.

- Dynamic compiler telemetry that can be used to look at intermediate
  representations such as AST trees, token streams, bytecode
  disassembly, and SigTrie dumps.

*Asyncify Fiber Mechanics for Interactive I/O*

One of the core problems in implementing interactive CLI languages in a
browser is that browsers have a single threaded, non-blocking event
loop. Blocking calls like \"Enter name here:\" (which waits for input to
standard input) would block the user\'s browser window.

*MOON* does this by allowing for *Asyncify Stack Suspension*:

1.  The JavaScript prompt handler is imported into the WebAssembly
    module and called by the runtime when \'*ask*\' is called within the
    module.

2.  Asyncify removes items from the call stack and pushes the currently
    executing execution fiber onto a memory buffer in WASM, returning
    control to the browser UI event loop.

3.  The Web interface presents an interactive prompt as input to the
    user.

4.  The JavaScript layer re-enters execution on user input, with all the
    same call stack, registers and evaluation state and continues the
    same way without interrupting the browser thread.

### Interactive Web Playground and Algorithm Showcases

The companion web application is created using React 19, Vite,
TypeScript, and responsive, modern design. The interface integrates:

1.  Monaco Editor Integration: Custom syntax highlighting tokenizers,
    bracket-matching and error markers in real-time.

2.  Interactive AST Visualizer: An alternative tree viewer that folds up
    into a small box and displays the hierarchical AST created by the
    compiler.

3.  Virtual ANSI Terminal: Provides color coded execution logs, runtime
    metrics and interactive input/output streams.

4.  Standard Algorithm Showcases: Preloaded benchmark algorithm suites
    that instantly verify the correctness of *MOON*\'s *pseudocode*
    expressiveness and runtime correctness in any modern web browser,
    such as Binary Search, Quicksort, Dijkstra\'s Shortest Path and
    Palindrome Verification.

## Summary of Methodology

The *MOON* programming language was designed completely in this chapter
and the methodology was presented. *MOON* is an executable *pseudocode*
environment built to be as transparent and efficient to execute as
possible, by combining a zero-allocation scanner, SigTrie guided Pratt
parser, a 61-opcode RISC bytecode ISA, a direct-threaded virtual machine
with IEEE 754 NaN-boxing, an iterative non-recursive garbage collector,
an embedded Language Server Protocol daemon, and a WebAssembly browser
runtime. Chapter Four, the physical implementation details, testing
harness and empirical benchmark evaluations of the developed system are
presented next.

# CHAPTER FOUR: SYSTEM IMPLEMENTATION AND TESTING

## System Implementation Environment and Toolchain

### Host Hardware and Operating System Environment

Implementation, profiling and empirical benchmarking of the *MOON*
compiler and virtual machine for the *MOON* programming language, and
the *MOON* developer ecosystem, took place on a dedicated Linux
development workstation. The following are part of the reference
platform specifications:

- Central Processing Unit (CPU): It is powered by 12th Gen Intel(R)
  Core(TM) i7-12700H with 14 physical cores (20 threads) running at a
  base clock frequency of 2.30 GHz (max boost frequency of 4.70 GHz)
  that includes a mix of 6 Performance-cores (12 threads) and 8
  Efficient-cores (8 threads). It has 24 MB of unified Intel Smart Cache
  (L3) processor cache, 1.25 MB of L2 cache per P-core and support for
  AVX2 and Fused Multiply-Add (FMA) vector extensions.

- Random Access Memory (RAM): 16.0 GB dual-channel DDR4 synchronous
  dynamic RAM operating at 3200 MT/s, providing high memory bandwidth
  and low-latency cache line transfers for memory-intensive garbage
  collection passes.

- Storage Subsystem: 1.0 TB NVMe PCIe 4.0 Solid-State Drive that
  provides a sequential read throughput of over 5,000 MB/s, ensuring
  that loading the source files of the compiler and POSIX file I/O
  operations does not suffer from disk I/O bottlenecks.

- Host Operating System: Ubuntu 22.04 LTS (Jammy Jellyfish) on top of
  Linux Kernel Version 6.5.0-x86_64. It was set up to use POSIX high
  resolution timers (CLOCK_MONOTONIC_RAW) to ensure sub-microsecond
  accuracy for empirical benchmark testing.

- Target WebAssembly Platform: The two new versions being evaluated are
  Google Chrome Version 122.0 (incorporating the V8 JavaScript /
  WebAssembly Engine) and Mozilla Firefox Version 123.0 (incorporating
  the SpiderMonkey Engine).

### The C99 Systems Programming Pipeline

All of *MOON* was written in a standard compliant ISO/IEC 9899:1999
(ANSI C99) source code. The choice of C99 as the base language of the
systems was made because of its deterministic memory layout, lack of
hidden runtime overheads, cross-platform compiler support and control
over bitwise word structures, which is important for IEEE 754
NaN-boxing.

The code base complements the systems-grade software quality and
long-term maintainability through engineering constraints:

1.  Zero Global State Pollution: The entire runtime state, such as
    evaluation stacks, call frame arrays, global hash tables, string
    intern pools, and garbage collector tracking metrics, are completely
    contained in an explicit VM virtual machine structure instance (VM
    vm) that is re-entrant. This design makes sure that each thread is
    isolated and allows for the embedding of many independent *MOON*
    virtual machine instances in a single OS process without any
    cross-talk or race conditions.

2.  Defensive Compilation Flags and Standards Conformance: The engine is
    compiled with GNU Compiler Collection (GCC 11.4.0) and LLVM/Clang
    14.0.0, using -O3 and -pedantic flags and aggressive optimizations:

gcc -std=c99 -O3 -Wall -Wextra -Wpedantic -Wno-unused-parameter
-D_POSIX_C_SOURCE=200809L -DMOON_DIRECT_THREADED -Isrc src/\*.c -o MOON
-lm

- -std=c99: Enforces strict conformance to the ANSI C99 standard,
  preventing the accidental introduction of compiler-specific dialect
  extensions outside of guarded macro configurations.

- -O3: Optimizes the compiler to run an aggressive sequence of passes,
  such as aggressive loop unrolling, function inlining, instruction
  scheduling and register allocation.

- -D_POSIX_C_SOURCE=200809L: Supports modern POSIX API functions such as
  monotonic clocks with high resolution (clock_gettime) and consistent
  file descriptor operations.

- -DMOON_DIRECT_THREADED: Allows the GNU C computed goto
  direct-threading dispatch loop, where the virtual machine doesn\'t
  support centralized switch statements, but instead uses first-class
  opcode jump tables.

3.  Continuous Dynamic Sanitizer Harness: AddressSanitizer
    (-fsanitize=address,leak) and UndefinedBehaviorSanitizer
    (-fsanitize=undefined) were used to compile and run all the code
    during development and regression testing. This high-level harness
    demonstrates that the compiler and virtual machine are free of
    memory leaks, heap buffer overflows, use-after-free memory locations
    and undefined bit-shift errors on all execution paths.

### Emscripten Cross-Compilation Pipeline

To provide a zero-install interactive browser experience and support
educational outreach, the entire *MOON* C99 engine is also compiled to
WebAssembly (WASM) using the Emscripten SDK (`emcc` Version 3.1.50).

To cross-compile the modular C source files to a standalone WebAssembly
binary and JavaScript glue layer, the Emscripten toolchain is used:

emcc src/main.c src/scanner.c src/parser.c src/ast.c src/sigtrie.c \\\
src/codegen.c src/emitter.c src/vm.c src/value.c src/object.c \\\
src/memory.c src/table.c src/cast.c src/subscript.c src/native.c \\\
src/lsp.c src/lib\_\*.c \\\
-O3 -std=c99 -DMOON_WASM \\\
-s WASM=1 \\\
-s
EXPORTED_FUNCTIONS=\"\[\'\_run_MOON_code\',\'\_lsp_process_message\',\'\_free\',\'\_malloc\'\]\"
\\\
-s EXPORTED_RUNTIME_METHODS=\"\[\'ccall\',\'cwrap\',\'allocateUTF8\'\]\"
\\\
-s ALLOW_MEMORY_GROWTH=1 \\\
-s ASYNCIFY=1 \\\
-o MOON-web/public/MOON.js

The compilation configuration is used to lay the following important
architectural bridges between the native C core and the web browser:

- `-s WASM=1`: Generates binary WebAssembly code following the
  WebAssembly Core Specification, a W3C standard.

- `-s EXPORTED_FUNCTIONS`: Passes the public C API functions to the
  JavaScript host run time. The entry point run\_*MOON*\_code runs
  scripts and the language server protocol daemon can communicate with
  the browser-based Monaco Editor through the JSON-RPC protocol as
  defined by lsp_process_message.

- `-s ALLOW_MEMORY_GROWTH=1`: Supports dynamic expansion of the
  WebAssembly linear memory heap, with 64 KB pages added to it as
  required as *MOON* programs are continuously instantiated with larger
  data structures.

- `-s ASYNCIFY=1`: Converts the synchronous C Call Stack to an
  asynchronous State Machine. If a *MOON* script performs an interactive
  input operation (such as a question \"Enter name: \"), the C runtime
  will pause the C stack and then give control back to the browser
  thread, to wait for the user to type in the answer in the UI, after
  which it will unwind and resume the C stack.

The whole pipeline produces just a single \"*MOON*.wasm\" binary file,
which is 184 Kilobytes in size. It has a very compact footprint,
downloading in less than 5 milliseconds even over regular 4G/broadband
networks, and ensuring sub-millisecond cold-start times in modern
browsers, without server-side execution containers.

### Codebase Modular Architecture

The *MOON* compiler and virtual machine engine consists of a set of 22
modular C source (.c) and header (.h) files within the src/ directory,
which make up the physical codebase. The subsystems are well defined,
communicating at well-defined procedure interface and data interface.

The complete physical module manifest is listed in Table 9, along with
functional domain responsibilities:

+----------------------+----------------------------------------------+
| **Module File(s)**   | **Functional Responsibility & Architectural  |
|                      | Domain**                                     |
+:=====================+:=============================================+
| common.h             | Global macros, standard C includes, platform |
|                      | toggles                                      |
+----------------------+----------------------------------------------+
| scanner.h /          | Zero-allocation lexical analyzer &           |
| scanner.c            | interpolation FSM                            |
+----------------------+----------------------------------------------+
| ast.h / ast.c        | Tagged union AST nodes & memory tree         |
|                      | construction                                 |
+----------------------+----------------------------------------------+
| sigtrie.h /          | Signature Trie prefix DFA for phrasal        |
| sigtrie.c            | subroutines                                  |
+----------------------+----------------------------------------------+
| parser.h / parser.c  | Vaughn Pratt TDOP parser & expression        |
|                      | resolver                                     |
+----------------------+----------------------------------------------+
| chunk.h / chunk.c    | Bytecode chunk dynamic array & constant pool |
|                      | storage                                      |
+----------------------+----------------------------------------------+
| codegen.h /          | AST-to-bytecode code generator & ghost frame |
| codegen.c            | manager                                      |
+----------------------+----------------------------------------------+
| emitter.h /          | Low-level opcode emitting & 2-pass jump      |
| emitter.c            | patcher                                      |
+----------------------+----------------------------------------------+
| value.h / value.c    | 64-bit IEEE 754 NaN-Boxing bitwise masks &   |
|                      | printing                                     |
+----------------------+----------------------------------------------+
| object.h / object.c  | Heap objects models (Strings, Ropes, Lists,  |
|                      | Blueprints)                                  |
+----------------------+----------------------------------------------+
| table.h / table.c    | FNV-1a Open-Addressing hash table with       |
|                      | linear probing                               |
+----------------------+----------------------------------------------+
| memory.h / memory.c  | Iterative Gray Stack GC & Adaptive heap      |
|                      | manager                                      |
+----------------------+----------------------------------------------+
| cast.h / cast.c      | Universal type casting &                     |
|                      | dictionary-to-blueprint conversions          |
+----------------------+----------------------------------------------+
| subscript.h /        | 1-based bipolar indexing & step-slicing      |
| subscript.c          | logic                                        |
+----------------------+----------------------------------------------+
| native.h / native.c  | Foreign Function Interface (FFI) & native    |
|                      | function descriptors                         |
+----------------------+----------------------------------------------+
| lib\_\*.c            | Core I/O, assertions, and primitives         |
|                      |                                              |
| lib_math.c           | ANSI C math functions                        |
|                      |                                              |
| lib_string.c         | String manipulations, splitting, trimming,   |
|                      | and joining                                  |
| lib_list.c           |                                              |
|                      | List Sorting, filtering and mapping          |
| list_io.c            |                                              |
|                      | Bufferd POSIX file I/O operations            |
+----------------------+----------------------------------------------+
| vm.h / vm.c          | Direct-threaded virtual machine & overload   |
|                      | dispatcher                                   |
+----------------------+----------------------------------------------+
| lsp.h / lsp.c        | JSON-RPC 2.0 Language Server Protocol daemon |
|                      | & oracle                                     |
+----------------------+----------------------------------------------+
| main.c               | CLI entry point, REPL loop and file runner   |
+----------------------+----------------------------------------------+

: []{#_Toc238667475 .anchor}Table 9 Source Codebase Physical
Architecture and Module Breakdown

## Core Subsystem Implementation Deep Dive

### Scanner & Tokenizer Implementation (src/scanner.c, src/scanner.h)

The lexical scanner is designed as a high performance, one pass consumer
of a stream of characters, with a very hard requirement that it must not
allocate anything during its processing. The scanner does not use
dynamic heap memory to store intermediate tokens, nor slice strings, but
instead has an internal sliding cursor over the source code buffer, and
returns 24-byte Token descriptor structures by value into the CPU
registers.

#### Structural Foundations: `Token` and `Scanner`

Definitions of Token and Scanner in src/scanner.h are a description of
the lexical analysis state:

typedef struct {\
TokenType type;\
const char \*start; // Pointer to the start of the token in source\
int length; // Length of the token in bytes\
int line; // 1-based source line number\
int column; // 1-based horizontal column coordinate\
const char \*errorMessage; // Dedicated field for scanner errors\
} Token;\
\
typedef struct {\
const char \*start;\
const char \*current;\
int line;\
int column;\
int interpolationDepth;\
bool multilineStack\[16\];\
bool preserveComments;\
} Scanner;

The physical layout of the `Token` structure achieves maximum data
density:

- `type`: An 8-bit or 32-bit TokenType Enum that indicates the lexical
  class associated with the token (either TOKEN_IDENTIFIER,
  TOKEN_NUMBER, TOKEN_LET or TOKEN_IF).

- `start` and `length`: A light weight character slice reference to the
  immutable source code buffer in memory, without a string duplication
  overhead.

- l`ine` and `column`: Source coordinate for diagnostics and mappings
  for Language Server Protocol.

- `errorMessage`: A valid tokens pointer, initialized to NULL. If there
  is an error, it points to a static string literal (e.g.,
  \"Unterminated string. \") without performing any dynamic string
  allocations.

The Scanner state holds the dual-pointer sliding window, (start and
current), the coordinates (line and column) and the synchronization
variables (interpolationDepth and multilineStack) of nested string
interpolation.

#### Token Construction Primitives: `makeToken()` and `errorToken()`

In src/scanner.c, two helper functions that allocate tokens are
provided:

static Token makeToken(TokenType type) {\
Token token;\
token.type = type;\
token.start = scanner.start;\
token.length = (int)(scanner.current - scanner.start);\
token.line = scanner.line;\
token.column = scanner.column - token.length;\
token.errorMessage = NULL;\
return token;\
}\
\
static Token errorToken(const char \*message) {\
Token token;\
token.type = TOKEN_ERROR;\
token.start = scanner.current - 1;\
token.length = 1;\
token.line = scanner.line;\
token.column = scanner.column - 1;\
token.errorMessage = message;\
return token;\
}

The length of each token is calculated on the fly in makeToken(), via
pointer subtraction (scanner.current - scanner.start). The horizontal
starting column is calculated as: current cursor position -- length of
the token. The synthetic token is marked with the TOKEN_ERROR token and
contains a pointer to a diagnostic message, which is kept in the static
storage to be retrieved by the parser in errorToken() and be used to
build a human-readable error description without doing any memory
cleanup.

#### Context-Sensitive String Scanning and Interpolation Engine

String literal analysis is driven by the state machine string that is
implemented in src/scanner.c. Single-line double quotes (\"\...\"),
multiline triple-single-quotes (\'\'\'\...\'\'\'), backslash escape
(\\\\), standard backslash escape (\\n, \\t, \\\"), and embedded
interpolation expression:

static Token string(bool isResuming, bool isMultiline) {\
for (;;) {\
char c = peek();\
if (isAtEnd()) {\
scanner.interpolationDepth = 0; // REPL unlock recovery\
return errorToken(\
isMultiline\
? \"Unterminated multiline string. Make sure to close it with \"\
\"(\'\'\').\"\
: \"Unterminated string. Make sure to close it with a \'\\\"\'.\");\
}\
\
// Double quote escape hatch (\"\")\
if (!isMultiline && c == \'\"\' && peekNext() == \'\"\') {\
advance(); // Consume first \"\
advance(); // Consume second \"\
continue;\
}\
\
// Standard backslash escape sequences\
if (c == \'\\\\\') {\
advance(); // Consume \'\\\'\
advance(); // Consume escaped character\
continue;\
}\
\
// Closing double-quote delimiter\
if (!isMultiline && c == \'\"\') {\
advance(); // Consume closing quote\
if (isResuming) {\
scanner.interpolationDepth\--;\
return makeToken(TOKEN_STRING_CLOSE);\
}\
return makeToken(TOKEN_STRING);\
}\
\
// Closing triple-quote delimiter for multiline strings\
if (isMultiline && c == \'\\\'\') {\
if (peekNext() == \'\\\'\' && scanner.current\[2\] == \'\\\'\') {\
advance(); advance(); advance();\
if (isResuming) {\
scanner.interpolationDepth\--;\
return makeToken(TOKEN_STRING_CLOSE);\
}\
return makeToken(TOKEN_STRING);\
}\
}\
\
// Interpolation expression trigger (\`)\
if (c == \'\`\') {\
if (peekNext() == \'\`\') {\
advance(); advance(); // Escaped backtick (\`\`)\
continue;\
}\
advance(); // Consume single backtick\
if (isResuming) {\
return makeToken(TOKEN_STRING_MIDDLE);\
}\
scanner.multilineStack\[scanner.interpolationDepth\] = isMultiline;\
scanner.interpolationDepth++;\
return makeToken(TOKEN_STRING_OPEN);\
}\
\
advance();\
}\
}

The string tokenizer is used to get rid of the syntactic ambiguity of
string interpolation by using a tri-state string token protocol:

1.  Opening Segment (`TOKEN_STRING_OPEN`): When an unescaped backtick
    (\`) in a string literal is recognized, if the string is multiline,
    it is recorded in multilineStack and the value of interpolationDepth
    is increased; then it returns TOKEN_STRING_OPEN. The parser then
    instantly switches to normal expression parsing.

2.  Intermediate Segments (`TOKEN_STRING_MIDDLE`): The parser finishes
    the inner expression and when it gets to the closing backtick, it
    re-enables string scanning (isResuming = true). Every word in
    between the two backticks will be output as TOKEN_STRING_MIDDLE if
    another backtick is present.

3.  Closing Segment (`TOKEN_STRING_CLOSE`): If the scanner detects the
    terminal quotation mark (\" or \'\"), then it decreases
    interpolationDepth and returns the TOKEN_STRING_CLOSE token,
    indicating the end of the interpolated expression chain.

### SigTrie Prefix Automaton & Expression Guards (`src/sigtrie.c`, `src/sigtrie.h`)

Multi-word identifiers (e.g., calculate (p) interest at (r) over (y))
that are not contiguous are encoded with the natural language
subroutines parser, which is built using the Signature Trie (SigTrie)
Deterministic Finite Automaton. The SigTrie stores the phrasal
signatures as a prefix tree with transitions as either literal keyword
labels or in the form of expression argument slots.

#### The SigTrie Data Model

These TrieNodes are the deterministic states in the signature automaton:

typedef Enum {\
NODE_LABEL, // Static keyword branch (e.g., \"of\", \"and\", \"by\")\
NODE_ARGUMENT // Expression slot placeholder (e.g., \$1, \$2)\
} PhraseNodeType;\
\
typedef Enum {\
TERMINAL_NONE,\
TERMINAL_PHRASE,\
TERMINAL_VARIABLE\
} TerminalType;\
\
typedef struct TrieNode {\
PhraseNodeType type;\
uint32_t labelHash; // Fast FNV-1a hash of keyword label\
char \*labelName; // Raw string representation\
int labelLength;\
int arity; // Parameter count at this state\
bool isLeadingArg; // True if argument precedes root word (infix)\
TerminalType terminalType;\
bool isCore;\
char \*mangledName; // Normalized runtime function symbol\
struct TrieNode \*\*children;\
int childCount;\
int childCapacity;\
} TrieNode;

These TrieNodes are the deterministic states in the signature automaton:

- `type`: Is used to tell the difference between literal keyword
  branches (NODE_LABEL) and parameter slots (NODE_ARGUMENT).

- `labelHash`: The 32-bit FNV-1a hash of the label text, so that child
  matching can be done in constant time ($O(1)$), without doing
  expensive strcmp operations.

- `arity`: Is the number of comma-separated expressions that are
  accepted at an argument slot (e.g., \$1 or \$2).

- `isLeadingArg`: The flags are used to specify phrase signatures in the
  middle of the phrase, between the primary argument and the root
  identifier *e.g. (p: Point)'s distance to (q: Point)).*

- `terminalType` and `mangledName`: When the execution is in an
  accepting terminal state (TERMINAL_PHRASE), mangledName returns the
  canonical mangled identifier (e.g.,
  calculate\$1interest#at\$1over\$1years) on which to search for mangled
  symbol tables to find the target subroutine.

#### Trie Branch Construction and FNV-1a Hash Matching

A SigTrie is created during compiler initialization and native library
bootstrapping, with subroutine signatures added to the global SigTrie
root table with addLabelBranch() and addArgumentBranch(), respectively,
in src/sigtrie.c:

TrieNode \*addLabelBranch(TrieNode \*current, const char \*label, int
length) {\
uint32_t hash = hashString(label, length);\
\
// Fast branch lookup via 32-bit hash comparison\
for (int i = 0; i \< current-\>childCount; i++) {\
if (current-\>children\[i\]-\>type == NODE_LABEL &&\
current-\>children\[i\]-\>labelHash == hash) {\
return current-\>children\[i\];\
}\
}\
\
// Allocate new DFA state and insert into dynamic child array\
TrieNode \*node = createSigTrieNode(NODE_LABEL);\
node-\>labelHash = hash;\
node-\>labelName = copyString(label, length);\
node-\>labelLength = length;\
\
addSigTrieChild(current, node);\
return node;\
}

The parser uses multi-word branching paths and these are pre-cached at
node creation, allowing the parser to traverse the paths in $O(L)$ time,
where $L$ is the length of the token that makes up the signature.

#### Lookahead Expression Boundary Guards: `canStartExpression()`

One of the main difficulties in the parsing of natural language is
avoiding the \"greedy multi-word identifier resolution\" problem that
arises when the multi-word identifier consists of words that could also
be part of a subsequent statement or binary operator. *MOON* fixes this
by adding a predicate to the parser, called *canStartExpression*(), in
src/parser.c:

static bool canStartExpression(TokenType type) {\
switch (type) {\
case TOKEN_IDENTIFIER:\
case TOKEN_NUMBER:\
case TOKEN_STRING:\
case TOKEN_STRING_OPEN:\
case TOKEN_LEFT_PAREN:\
case TOKEN_LEFT_BRACKET:\
case TOKEN_LEFT_BRACE:\
case TOKEN_MINUS:\
case TOKEN_BANG:\
case TOKEN_NOT:\
case TOKEN_TRUE:\
case TOKEN_FALSE:\
case TOKEN_NIL:\
return true;\
default:\
return false;\
}\
}

When the parser traverses a `NODE_ARGUMENT` slot in the SigTrie, it
checks whether the lookahead token satisfies `canStartExpression()`. If
the lookahead token cannot initiate an expression (for instance,
encountering `\n`, `EOF`, `end`, `else`, `be`, `to`, or binary
operators), the Trie traversal halts immediately without backtracking.
This guarantees that multi-word phrases and arithmetic expressions are
parsed deterministically without combinatorial lookahead explosion.

### Pratt Parser & Tagged-Union AST Construction (`src/parser.c`, `src/ast.c`, `src/ast.h`)

The compiler frontend uses a vocabulary of operators with a top down,
operator precedence parser. The parser builds an Abstract Syntax Tree
(AST) built with homogeneous 64-byte Node structures, using dynamic
memory pooling.

#### The 38-Variant Tagged Union AST Node Hierarchy

The full AST node hierarchy in src/ast.h is based on a very
memory-efficient union type, with a specific tag to identify the type of
node:

The sNode layout has a number of important architectural
characteristics:

- type: One of 38 different syntactic node categories (e.g.,
  NODE_LITERAL, NODE_BINARY, NODE_PHRASAL_CALL, NODE_CHAIN,
  NODE_COMPREHENSION).

- parent: A backlink containing a pointer to the enclosing parent AST
  node for upward traversing the tree during semantic analyses, sticky
  pronoun resolution and symbol scope validation.

- as: A union with a tag containing some specific structs for each
  production of a grammar. For example, BinaryPayload holds left,
  opToken, and right; ForPayload wraps the iterator variable token,
  optional secondary index token (hasIndex), sequence expression node,
  and loop body block.

typedef struct sNode Node;\
\
DECLARE_ARRAY(Node \*, NodeArray)\
DECLARE_ARRAY(Token, TokenArray)\
\
struct sNode {\
NodeType type;\
Node \*parent;\
int line;\
\
union {\
LiteralPayload literal;\
VariablePayload variable;\
BinaryPayload binary;\
UnaryPayload unary;\
PropertyPayload property;\
CallPayload call;\
PhrasalCallPayload phrasalCall;\
InterpolationPayload interpolation;\
SingleExprPayload singleExpr;\
SetPayload set;\
IfPayload ifStmt;\
WhilePayload whileStmt;\
ForPayload forStmt;\
BlockPayload block;\
LetPayload let;\
FunctionPayload function;\
RangePayload range;\
CastPayload cast;\
ListPayload list;\
DictPayload dict;\
SubscriptPayload subscript;\
TypeDeclPayload typeDecl;\
InstantiatePayload instantiate;\
ComprehensionPayload comprehension;\
KeepPayload keepStmt;\
ChainPayload chain;\
ExtensionMethodPayload extensionMethod;\
} as;\
};

#### The Pratt Precedence Dispatch Loop

The classic Pratt binding power loop is used to drive parsing of
expressions in parser.c:

static Node \*parsePrecedence(Parser \*parser, Precedence precedence) {\
advance(parser);\
ParseFn prefixRule = getRule(parser-\>previous.type)-\>prefix;\
if (prefixRule == NULL) {\
error(parser, \"Expected expression.\");\
return NULL;\
}\
\
Node \*expr = prefixRule(parser);\
\
while (precedence \<= getRule(parser-\>current.type)-\>precedence) {\
advance(parser);\
ParseFn infixRule = getRule(parser-\>previous.type)-\>infix;\
expr = infixRule(parser, expr);\
}\
\
return expr;\
}

The algorithm functions in simple and very efficient manner:

1.  advance() is used to comsume the first token in the expression.

2.  The parser calls the dispatch table getRule to get a parsing
    function for a prefix (nud / null denotation). No prefix rule does
    exist, then a syntax error will be raised.

3.  The prefix function performs the \"prefix\" operation, which is the
    first element on the left-hand operand, such as a literal or
    variable.

4.  The while loop checks the binding power of next token
    (parser-\>current.type). If the precedence of the incoming token is
    higher than or equal to the current context\'s binding power
    threshold, then the incoming token is consumed and the infix parsing
    function (*led* / left denotation) for the precedence of the
    incoming token is invoked, where the previous expr is the left
    operand of the infix parsing function.

5.  As soon as a token is seen that has lower binding power than the one
    currently being processed, the loop is broken and the finished
    expression sub-tree is returned.

### Single-Pass Bytecode Emitter & Scope Manager (`src/codegen.c`, `src/emitter.c`)

The code generation subsystem converts the high-level AST into
linear-sized chunks of bytecode. Lexical scope is tracked, local
variables are allocated slots on the stack and offsets for control flow
jumps are computed with a two-pass backpatching algorithm.

#### Lexical Scope Stack and Symbol Resolution

The Local and Compiler structures defined in src/codegen.c are used to
track local variable bindings at compile time:

typedef struct {\
Token name;\
int depth;\
bool isCaptured;\
int slot; // Physical VM stack slot index\
} Local;\
\
typedef struct Compiler {\
struct Compiler \*enclosing;\
ObjFunction \*function;\
FunctionType type;\
Chunk \*chunk;\
Local locals\[UINT8_COUNT\];\
int localCount;\
int scopeDepth;\
int temporaries;\
} Compiler;

Variable resolution is done by resolveLocal():

int resolveLocal(Compiler \*compiler, Token \*name) {\
for (int i = compiler-\>localCount - 1; i \>= 0; i\--) {\
Local \*local = &compiler-\>locals\[i\];\
if (identifiersEqual(name, &local-\>name)) {\
if (local-\>depth == -1) {\
error(compiler-\>parser, \"Cannot read variable in its own
initializer.\");\
}\
return local-\>slot;\
}\
}\
return -1; // Not found in local scope; falls back to global lookup\
}

The lexical resolver traverses the local variables in reverse order
starting from the innermost local variable and leading up to the base:

- If a matching identifier is discovered, whose depth is -1, then the
  compiler generates a compile time diagnostic, which will not allow an
  uninitialized self-referential read (e.g., let x be x + 1).

- If a declared local is found, then its physical stack slot offset is
  returned, which will cause the emitter to emit a fast OP_GET_LOCAL or
  OP_SET_LOCAL instruction.

- If no local symbol is found, then resolveLocal() returns "-1", which
  causes the code generator to output an OP_GET_GLOBAL instruction to
  the target machine that refers to the string constant table in the
  module.

#### Two-Pass Jump Backpatching Protocol

The forward branches (if-conditional jumps or while loop exits) don\'t
know the offsets of the target bytes until the nested body block is
compiled; for this reason, the emitter uses a two-pass backpatching
approach:

int emitJump(uint8_t instruction) {\
emitByte(instruction);\
emitByte(0xff); // Placeholder high-order byte\
emitByte(0xff); // Placeholder low-order byte\
return currentChunk()-\>count - 2;\
}\
\
void patchJump(int offset) {\
// Compute relative jump displacement\
int jump = currentChunk()-\>count - offset - 2;\
if (jump \> UINT16_MAX) {\
error(currentCompiler()-\>parser, \"Control flow jump exceeds 64KB
bytecode limit.\");\
}\
currentChunk()-\>code\[offset\] = (jump \>\> 8) & 0xff;\
currentChunk()-\>code\[offset + 1\] = jump & 0xff;\
}

If a conditional jump instruction is needed (OP_JUMP_IF_FALSE or
OP_JUMP), emitJump() will emit the opcode and then 2 0xff\'s as
placeholders followed by the return of the index of the 0xff\'s. Upon
completion of compilation of the branch body patchJump() determines the
precise relative offset $\Delta\text{=count} - \text{offset} - 2$,
performs a check on the correctness of the offset $\Delta \leq 65535$,
and replaces the 16-bit operand with this relative offset in big-endian
byte order.

### Direct-Threaded Virtual Machine Core (`src/vm.c`, `src/vm.h`)

*MOON* runtime virtual machine is an implementation in the form of a
direct-threaded stack-based bytecode evaluation engine. The engine is
able to defeat the profound branch misprediction penalty of switch-based
dispatch loops by using GNU C computed gotos to dispatch instructions
directly between the opcode handlers in a block of machine code, with a
first-class label syntax of machine code instructions.

#### The Execution State: `Call Frame` and `VM`

The runtime evaluation environment specified in src/vm.h contains
everything that needs to be isolated from other contexts, from register
windows and garbage collection anchors:

`typedef`` ``struct`` ``{`\
`  ObjFunction ``*``function``;`\
`  ``uint8_t`` ``*``ip``;``           ``// Instruction pointer`\
`  Value ``*``slots``;``          ``// Base of frame's stack window`\
`  Table ``*``globals``;``        ``// Module global namespace`\
`  Value stickySubject``;``   ``// Chained relational comparison register`\
`}`` ``Call Frame``;`\
\
`typedef`` ``struct`` ``{`\
`  ``Call Frame`` frames``[``FRAMES_MAX``];`\
`  ``int`` frameCount``;`\
`  Value stack``[``STACK_MAX``];`\
`  Value ``*``stackTop``;`\
`  Table globals``,`` strings``,`` loadedModules``;`\
`  Obj ``*``objects``;``          ``// GC heap head`\
`  ``size_t`` bytesAllocated``;`\
`  ``size_t`` nextGC``;`\
`  Obj ``**``grayStack``;``       ``// Non-recursive GC worklist`\
`  ``int`` grayCount``;`\
`  ``int`` grayCapacity``;`\
`  ``bool`` allowGC``;`\
`}`` VM``;`

Strict memory boundaries, high data locality are enforced by runtime
architecture:

- `Call Frame`: Represents an active subroutine activation record, and
  ip points directly to the current executing bytecode instruction in
  the function\'s bytecode chunk, slots point directly into the
  contiguous vm.stack array, thus taking a zero-copy sliding window of
  the function\'s arguments and local variables. In a chained relational
  operation (e.g., 10 \< x \< 20), stickySubject will store the left
  operand in the cache.

- `VM`: In a normal arithmetic expression, in a normal call to a
  function, there is no heap allocation of frames or stack evaluation
  values (FRAMES_MAX = 64, STACK_MAX = 2048; they have a fixed size),
  and no heap allocation for storing interned string identifiers or
  dynamic module bindings (globals, strings and loadedModules are stored
  in open addressed hash tables).

#### Direct-Threaded Computed `goto` Dispatch Loop

The inner evaluation loop in src/vm.c is statically set up with the
addresses of the labels for each of the 61 opcodes of the bytecode:

`static`` InterpretResult run``()`` ``{`\
`  ``Call Frame`` ``*``frame ``=`` ``&``vm``.``frames``[``vm``.``frameCount ``-`` ``1``];`\
`  ``register`` ``uint8_t`` ``*``ip ``=`` frame``->``ip``;`\
`  ``uint8_t`` instruction``;`\
\
`  ``static`` ``void`` ``*``dispatchTable``[]`` ``=`` ``{`\
`    ``&&``TARGET_OP_CONSTANT``,`` ``&&``TARGET_OP_CONSTANT_LONG``,`` ``&&``TARGET_OP_PUSH_BYTE``,`\
`    ``&&``TARGET_OP_NIL``,`` ``&&``TARGET_OP_TRUE``,`` ``&&``TARGET_OP_FALSE``,`\
`    ``&&``TARGET_OP_POP``,`` ``&&``TARGET_OP_POP_N``,`` ``&&``TARGET_OP_GET_LOCAL``,`` ``&&``TARGET_OP_SET_LOCAL``,`\
`    ``&&``TARGET_OP_GET_LOCAL_LONG``,`` ``&&``TARGET_OP_SET_LOCAL_LONG``,`\
`    ``&&``TARGET_OP_GET_GLOBAL``,`` ``&&``TARGET_OP_DEFINE_GLOBAL``,`` ``&&``TARGET_OP_SET_GLOBAL``,`\
`    ``&&``TARGET_OP_ADD``,`` ``&&``TARGET_OP_ADD_INPLACE``,`` ``&&``TARGET_OP_SUBTRACT``,`` ``&&``TARGET_OP_MULTIPLY``,`\
`    ``&&``TARGET_OP_DIVIDE``,`` ``&&``TARGET_OP_MOD``,`` ``&&``TARGET_OP_JUMP_IF_FALSE``,`` ``&&``TARGET_OP_NEGATE``,`\
`    ``&&``TARGET_OP_JUMP``,`` ``&&``TARGET_OP_LOOP``,`` ``&&``TARGET_OP_EQUAL``,`` ``&&``TARGET_OP_GREATER``,`\
`    ``&&``TARGET_OP_LESS``,`` ``&&``TARGET_OP_NOT``,`` ``&&``TARGET_OP_BUILD_STRING``,`` ``&&``TARGET_OP_BUILD_LIST``,`\
`    ``&&``TARGET_OP_BUILD_DICT``,`` ``&&``TARGET_OP_BUILD_UNION``,`` ``&&``TARGET_OP_GET_PROPERTY``,`\
`    ``&&``TARGET_OP_SET_PROPERTY``,`` ``&&``TARGET_OP_GET_SUBSCRIPT``,`` ``&&``TARGET_OP_SET_SUBSCRIPT``,`\
`    ``&&``TARGET_OP_GET_END_INDEX``,`` ``&&``TARGET_OP_RANGE``,`` ``&&``TARGET_OP_FOR_ITER``,`\
`    ``&&``TARGET_OP_FOR_ITER_LONG``,`` ``&&``TARGET_OP_GET_ITER``,`` ``&&``TARGET_OP_GET_ITER_VALUE``,`\
`    ``&&``TARGET_OP_GET_ITER_VALUE_LONG``,`` ``&&``TARGET_OP_CALL``,`` ``&&``TARGET_OP_TYPE_DEF``,`\
`    ``&&``TARGET_OP_INSTANTIATE``,`` ``&&``TARGET_OP_DEFINE_METHOD``,`` ``&&``TARGET_OP_CAST``,`\
`    ``&&``TARGET_OP_LOAD``,`` ``&&``TARGET_OP_KEEP_LIST``,`` ``&&``TARGET_OP_KEEP_DICT``,`` ``&&``TARGET_OP_RETURN``,`\
`    ``&&``TARGET_OP_PUSH_SEQUENCE``,`` ``&&``TARGET_OP_PUSH_STICKY``,`` ``&&``TARGET_OP_POP_STICKY``,`\
`    ``&&``TARGET_OP_SET_STICKY``,`` ``&&``TARGET_OP_LOAD_STICKY``,`` ``&&``TARGET_OP_SHOW_REPL``,`\
`    ``&&``TARGET_OP_INVOKE``,`` ``&&``TARGET_OP_DEFINE_EXTENSION_METHOD`\
`  ``};`\
\
`  ``#define READ_BYTE``()`` ``(*``ip``++)`\
`  ``#define DISPATCH``()`` ``do`` ``{`` instruction ``=`` ``READ_BYTE``();`` ``goto`` ``*``dispatchTable``[``instruction``];`` ``}`` ``while`` ``(``false``)`\
\
`  DISPATCH``();`\
\
`TARGET_OP_ADD``:`` ``{`\
`    Value b ``=`` peek``(``0``);`\
`    Value a ``=`` peek``(``1``);`\
`    ``if`` ``(``IS_NUMBER``(``a``)`` ``&&`` IS_NUMBER``(``b``))`` ``{`\
`      pop``();`\
`      vm``.``stackTop``[-``1``]`` ``=`` NUMBER_VAL``(``AS_NUMBER``(``a``)`` ``+`` AS_NUMBER``(``b``));`\
`      DISPATCH``();`\
`    ``}`\
`    ``if`` ``(``IS_OBJ``(``a``)`` ``&&`` IS_OBJ``(``b``)`` ``&&`` IS_STRING``(``a``)`` ``&&`` IS_STRING``(``b``))`` ``{`\
`      pop``();`\
`      vm``.``stackTop``[-``1``]`` ``=`` OBJ_VAL``(``concatenateRopes``(``AS_STRING``(``a``),`` AS_STRING``(``b``)));`\
`      DISPATCH``();`\
`    ``}`\
`    THROW_ERROR``(``ERR_TYPE``,`` ``"Math operations require numbers or strings."``,`\
`                ``"Cannot add type ``%s`` and ``%s``."``,`` TYPE_NAME``(``a``),`` TYPE_NAME``(``b``));`\
`  ``}`\
\
`TARGET_OP_GET_LOCAL``:`` ``{`\
`    ``uint8_t`` slot ``=`` READ_BYTE``();`\
`    push``(``frame``->``slots``[``slot``]);`\
`    DISPATCH``();`\
`  ``}`\
\
`TARGET_OP_RETURN``:`` ``{`\
`    Value result ``=`` pop``();`\
`    ``if`` ``(``frame``->``function``->``isTopLevel ``&&`` frame``->``function``->``module ``!=`` NULL``)`` ``{`\
`      result ``=`` OBJ_VAL``(``frame``->``function``->``module``);`\
`    ``}`\
`    vm``.``frameCount``--;`\
`    ``if`` ``(``vm``.``frameCount ``==`` ``0``)`` ``{`\
`      pop``();`\
`      ``return`` INTERPRET_OK``;`\
`    ``}`\
`    vm``.``stackTop ``=`` frame``->``slots``;`\
`    push``(``result``);`\
`    frame ``=`` ``&``vm``.``frames``[``vm``.``frameCount ``-`` ``1``];`\
`    ip ``=`` frame``->``ip``;`\
`    DISPATCH``();`\
`  ``}`\
`}`

The execution flow illustrates a couple of key optimizations to the
systems:

1.  Computed Goto Branching: Each opcode handler ends in a direct
    indirect jump to the next handler\'s machine instruction entry
    point, through the goto dispatchTable\[instruction\]. Modern
    superscalar CPUs do use branch target buffers (BTB) that are able to
    predict branch transitions to within more than 95%, thereby avoiding
    the entire penalty of branch mispredictions in switch statements.

2.  Direct Stack Window Mutation: The operands inspection is done using
    peek(0) and peek(1) in arithmetic operations such as the
    TARGET_OP_ADD case, operand is popped from the stack and vm is
    directly overwritten. Use the result to replace the top value of the
    stack with its value. This reduces the amount of memory bus activity
    and decreases the amount of redundant stack pointer increments.

3.  Activation Frame Unwinding: The stack pointer is immediately set to
    the base of the callee frame (vm.) in TARGET_OP_RETURN. The slots
    are stored consecutively in a stack (stackTop = frame-\>slots) and
    all the callee\'s local variables are popped from it in $O(1)$ time
    before the call result is pushed onto it.

### NaN-Boxed Value Representation & Dynamic Objects (`src/value.c`, `src/value.h`, `src/object.c`)

*MOON* implements a NaN-boxing scheme based on 64-bit IEEE 754
floating-point for all run-time data values. It provides architectural
support to represent floating-point doubles, 32-bit integers, Booleans,
nil, and 64-bit heap object pointers as a single uniform 8-byte word,
without heap wrapping or tagged struct bloat.

#### Bitwise NaN-Boxing Masks and Type Invariants

The bitwise structure specified in src/value.h is based on the IEEE 754
quiet NaN (QNAN) bit patterns:

typedef uint64_t Value;\
\
#define SIGN_BIT ((uint64_t)0x8000000000000000)\
#define QNAN ((uint64_t)0x7ffc000000000000)\
\
#define TAG_NIL 1 // 01\
#define TAG_FALSE 2 // 10\
#define TAG_TRUE 3 // 11\
#define TAG_EMPTY 4 // 100\
#define TAG_TOMB 5 // 101\
\
#define NUMBER_VAL(num) numToValue(num)\
#define NIL_VAL ((Value)(uint64_t)(QNAN \| TAG_NIL))\
#define FALSE_VAL ((Value)(uint64_t)(QNAN \| TAG_FALSE))\
#define TRUE_VAL ((Value)(uint64_t)(QNAN \| TAG_TRUE))\
#define BOOL_VAL(b) ((b) ? TRUE_VAL : FALSE_VAL)\
#define OBJ_VAL(obj) ((Value)(SIGN_BIT \| QNAN \|
(uint64_t)(uintptr_t)(obj)))\
\
#define IS_NUMBER(value) (((value) & QNAN) != QNAN)\
#define IS_NIL(value) ((value) == NIL_VAL)\
#define IS_BOOL(value) (((value) \| 1) == TRUE_VAL)\
#define IS_OBJ(value) (((value) & (SIGN_BIT \| QNAN)) == (SIGN_BIT \|
QNAN))\
\
#define AS_NUMBER(value) valueToNum(value)\
#define AS_BOOL(value) ((value) == TRUE_VAL)\
#define AS_OBJ(value) ((Obj \*)(uintptr_t)((value) & \~(SIGN_BIT \|
QNAN)))

This encoding has three different representations of value in its
structure and hardware:

1.  Numeric Primitives (`IS_NUMBER`): Any IEEE 754 double whose exponent
    bits are not equal to the complete QNAN mask is considered as a raw
    double-precision floating point number. Double-to-Value conversions
    (numToValue) are compiled down to zero cost register moves (movq).

2.  Singleton Primitives (`NIL_VAL`, `TRUE_VAL`, `FALSE_VAL`):
    Primitives are represented by a sequence of the QNAN bits followed
    by small non-zero integer tags (3 bits at the lowest part of the
    mantissa). Type checking is performed in one bitwise operation, such
    as (value \| 1) == TRUE_VAL is checked to perform type checking for
    *true* and *false*.

3.  Heap Object Pointers (`OBJ_VAL`): User-space virtual address only
    use the bottom 48 bits (bits 0-47) on x64 architectures. The lower
    48 bits put the raw 64-bit pointer Obj into safe storage by setting
    both SIGN_BIT (bit 63) and the QNAN mask (50-62). This can be done
    with only one bitwise AND operation on the value (value &
    \~(SIGN_BIT \| QNAN)) with AS_OBJ.

#### Heap Object Models: `Obj`, `ObjString`, `ObjList`, and `ObjInstance`

All of the dynamic heap objects use the same intrusive header structure
Obj, which is defined in src/object.h, to create an intrusive
singly-linked list of all the allocations currently active:

typedef struct Obj {\
ObjType type;\
bool isMarked;\
struct Obj \*next; // Intrusive GC linked list\
} Obj;\
\
struct ObjString {\
Obj obj;\
int length;\
char \*chars;\
uint32_t hash;\
ObjString \*left; // Rope binary tree node\
ObjString \*right;\
};\
\
struct ObjList {\
Obj obj;\
int count;\
int capacity;\
Value \*items;\
};\
\
struct ObjInstance {\
Obj obj;\
ObjType \*type;\
Table fields;\
};

The object hierarchy has special memory layouts:

- `Obj`: Has the 8-bit type tag, the garbage collection isMarked
  liveness flag, and the next pointer that joins the object into
  vm.objects.

- `ObjString`: Supports the use of hybrid string. Flat strings have the
  bytes of UTF-8 characters stored in chars along with a pre-computed
  FNV-1a hash value. String concatenation is implemented with binary
  Rope tree (left and right), which needs only O(1) time for string
  concatenation without buffer bytes copying.

- `ObjList`: Implemented with dynamic array of 64-bit NaN-boxed
  valuetype elements that grows by a factor of 2 when count = capacity.

- `ObjInstance`: Holds an entry for instantiated Type Blueprints, with a
  pointer to its structure\'s ObjType descriptor, and an open-addressing
  Table of instance field values.

### Iterative Mark-and-Sweep Garbage Collector (`src/memory.c`, `src/memory.h`)

The dynamic memory management in *MOON* is controlled by a very
carefully designed, non-recursive, tri-color mark and sweep garbage
collector. The collector does not use any recursion, but instead employs
an explicit, heap-allocated Gray Stack worklist to prevent CPU
call-stack overflow vulnerabilities on deeply linked or pathological
object graphs (e.g., deeply nested binary trees and linked lists with
recursion depths \> 100,000).

#### The Four-Phase Garbage Collection Pipeline

src/memory.c is garbage-collected in four deterministically predictable
stages:

`void`` collectGarbage``()`` ``{`\
`  markRoots``();``                   ``// Phase 1: Enumerate stack and global roots`\
`  traceReferences``();``             ``// Phase 2: Traverse object graph iteratively`\
`  tableRemoveWhite``(&``vm``.``strings``);`` ``// Phase 3: Purge unreferenced interned strings`\
`  sweep``();``                       ``// Phase 4: Reclaim unreached white objects`\
`  `\
`  vm``.``nextGC ``=`` vm``.``bytesAllocated ``*`` ``2``;`` ``// Adaptive threshold doubling`\
`  ``if`` ``(``vm``.``nextGC ``<`` ``1024`` ``*`` ``1024``)`` ``{`\
`    vm``.``nextGC ``=`` ``1024`` ``*`` ``1024``;`\
`  ``}`\
`}`

This pipeline guarantees that memory is safe:

1.  Phase 1: Root Identification (`markRoots()`): The collector is
    scanning all of the slots where the execution stack is active
    (vm.stack).Every object that can be directly accessed from the heap
    is pushed on the gray worklist (such as numberType, stringType,
    listType, call frame function closures, sticky subject registers,
    global symbol tables, imported module namespaces).

2.  Phase 2: Iterative Object Graph Traversal (`traceReferences()`):
    Objects are popped from vm.grayStack. The processed photographs were
    also colored black and converted to black and white using
    blackenObject(). Any other heap objects that are referenced by a
    gray object (such as list elements, dictionary hash entries,
    blueprint instances or rope children) get colored grey and added to
    the worklist. The above loop is repeated until vm.grayCount is zero,
    so that all reachable objects will be marked black without using up
    any OS call stack frames.

3.  Phase 3: Weak String Intern Purging (`tableRemoveWhite()`): Before
    sweeping unreachable objects, the collector scans the global string
    intern table (vm.strings). All strings that are entered into the
    table and not marked are removed from the hash table. This will keep
    dangling pointers from existing and will also avoid data duplication
    for future evaluations.

4.  Phase 4: Linear Sweep (`sweep()`): It walks the intrusive vm.objects
    linked list from the engine. When an object is marked the isMarked
    flag is set to false, so it can be marked again during the next
    cycle. When an object is unreached (white) it is removed from the
    list and is returned to the system heap immediately by freeObject().

Using adaptive GC pacing, the vm is adjusted dynamically to keep the
pacing of the GC.nextGC. The collection threshold is adjusted to be
double the remaining allocated bytes (vm. after each sweep. More than a
minimum baseline threshold of 1 MB (bytesAllocated 2). This translates
to amortizing GC pause times over lots of executions and without memory
bloat.

static void markRoots() {\
// Stack roots\
for (Value \*slot = vm.stack; slot \< vm.stackTop; slot++) {\
markValue(\*slot);\
}\
// Call Frame closures and sticky subjects\
for (int i = 0; i \< vm.frameCount; i++) {\
markObject((Obj \*)vm.frames\[i\].function);\
markValue(vm.frames\[i\].stickySubject);\
}\
// Global symbol tables and native type blueprints\
markTable(&vm.globals);\
markTable(&vm.loadedModules);\
markObject((Obj \*)vm.numberType);\
markObject((Obj \*)vm.stringType);\
markObject((Obj \*)vm.listType);\
markObject((Obj \*)vm.dictType);\
}\
\
static void traceReferences() {\
while (vm.grayCount \> 0) {\
Obj \*object = vm.grayStack\[\--vm.grayCount\];\
blackenObject(object);\
}\
}\
\
static void sweep() {\
Obj \*previous = NULL;\
Obj \*object = vm.objects;\
\
while (object != NULL) {\
if (object-\>isMarked) {\
object-\>isMarked = false; // Reset mark for next cycle\
previous = object;\
object = object-\>next;\
} else {\
Obj \*unreached = object;\
object = object-\>next;\
if (previous != NULL) {\
previous-\>next = object;\
} else {\
vm.objects = object;\
}\
freeObject(unreached);\
}\
}\
}

### Multiple Dispatch, Universal Casting & Subscript Indexing (`src/cast.c`, `src/subscript.c`)

*MOON*\'s universal casting engine and bipolar subscript indexing
subsystem provide powerful typing while continuing to maintain the
flexibility of dynamic scripting.

#### Prototype-Free Structural Hydration

For seamless dictionary-to-blueprint hydration, the casting subsystem
for universals (see src/cast.c) was introduced. A strongly typed Type
Blueprint (e.g., let u be userDict as User) is created at runtime, and
the fields are structurally validated and filled with default values:

bool executeCast(Value val, ObjType \*targetType, Value \*result) {\
if (IS_DICT(val) && targetType-\>type == OBJ_TYPE_BLUEPRINT) {\
ObjDict \*dict = AS_DICT(val);\
ObjInstance \*instance = newInstance(targetType);\
push(OBJ_VAL(instance));\
\
// Strict field hydration\
for (int i = 0; i \< targetType-\>properties.capacity; i++) {\
Entry \*entry = &targetType-\>properties.entries\[i\];\
if (!IS_EMPTY(entry-\>key)) {\
Value dictVal;\
if (tableGet(&dict-\>fields, entry-\>key, &dictVal)) {\
tableSet(&instance-\>fields, entry-\>key, dictVal);\
} else {\
tableSet(&instance-\>fields, entry-\>key, entry-\>value); // Default
fallback\
}\
}\
}\
pop();\
\*result = OBJ_VAL(instance);\
return true;\
}\
// Standard primitive conversions (Number, String, List)\...\
return false;\
}

If there is a blueprint field in the source dictionary, the value of
that field is taken from the dictionary and recorded into the new
ObjInstance. The runtime will automatically fill in the field if it is
not present in the dictionary, so there is no need to use boilerplate
constructors to ensure complete integrity of the object.

#### 1-Based Bipolar Subscript Indexing & Slicing

*MOON* indexes collections with 1-based indexing, with negative offsets
for indexing from the end of the collection, to provide an intuitive
experience when doing analytical programming.

src/subscript.c resolves subscripts to 0-based memory addresses, and
converts 1-based user coordinates into them.

bool executeGetSubscript(Value seqVal, Value indexVal, Value \*result)
{\
if (IS_LIST(seqVal)) {\
ObjList \*list = AS_LIST(seqVal);\
if (IS_NUMBER(indexVal)) {\
int userIndex = (int)AS_NUMBER(indexVal);\
if (userIndex == 0) {\
runtimeErrorDetailed(ERR_RUNTIME, \"MOON lists start at index 1!\",
\"Index out of bounds.\");\
return false;\
}\
// Bipolar conversion: 1-based positive or negative offset\
int index = userIndex \> 0 ? userIndex - 1 : list-\>count + userIndex;\
if (index \< 0 \|\| index \>= list-\>count) {\
runtimeErrorDetailed(ERR_RUNTIME, \"Index exceeds list bounds.\",
\"Index out of bounds.\");\
return false;\
}\
\*result = list-\>items\[index\];\
return true;\
}\
}\
// Dictionary hashing and String slicing implementations\...\
return false;\
}

There are two ways in which the index mapping works:

- Positive 1-Based Indices ($k\text{>}0$): A list access, like
  `items[1]``,` maps to the array slot index $k - 1\text{=}0$.

- Negative Relative Indices ($k\text{<}0$): A list access such as
  `items[-1]` (the last element, first element from behind) maps to
  array slot index $N\text{+}k\text{=}N - 1$, where $N$ is `list→count.`

- Zero Index Protection ($k\text{=}0$): Accessing something like
  `items[0]` is explicitly trapped and rejected with a reminding runtime
  error (`"``MOON`` lists start at index 1!"`), removing 0-based
  off-by-one errors.

### Standard Library & Foreign Function Interface (`src/native.c`, `src/native.h`)

The run time core provides a flexible Foreign Function Interface (FFI)
to link with the native ANSI C functions into *MOON*\'s phrasal
subroutine Trie and module tables.

#### Native Subroutine Registration Architecture

The native library modules are registered when the engine is
bootstrapped using registerNativePhrasal(), and the REGISTER_PHRASE
macro in src/native.h:

void registerNativePhrasal(ObjModule \*module, const char \*root, const
char \*path,\
int arity, const char \*mangledName, NativeFn function,\
ObjType \*\*expectedTypes) {\
registerSignature(root, path, mangledName);\
ObjNative \*native = newNative(function, mangledName, arity);\
tableSet(&module-\>fields, OBJ_VAL(copyString(mangledName,
strlen(mangledName))),\
OBJ_VAL(native));\
}\
\
#define REGISTER_PHRASE(module, root, path, arity, mangledName, fn,
\...) \\\
do { \\\
ObjType \*types\[\] = {\_\_VA_ARGS\_\_}; \\\
registerNativePhrasal(module, root, path, arity, mangledName, fn, \\\
(arity) \> 0 ? types : NULL); \\\
} while (0)

During registration:

1.  The signature is stored in the global SigTrie automaton using
    registerSignature(), where the signature consists of several
    (phrasal) keyword tokens which are then recognized during syntax
    analysis by the Pratt parser.

2.  newNative() allocates a ObjNative object on the heap and wraps the C
    function pointer (NativeFn) and parameter arity and mangled symbol.

3.  tableSet() \'sets\' the symbol name of the ObjNative into the field
    table of the dispatching module, to be accessed by the virtual
    machine.

## Developer Tooling and Web Ecosystem Implementation

One of the key design objectives of *MOON* is to make developer
ergonomics, diagnostics and tooling first-class citizens of *MOON* and
part of the language run-time and web platform.

### Diagnostics Engine & Levenshtein Typo Oracle (`src/lsp.c`, `src/error.c`)

The *MOON* compiler frontend does not just spit out a syntax error when
it encounters an undefined identifier, an invalid keyword or mismatched
phrasal signature. Rather, the src/lsp.c and src/error.c diagnostics
engine asks an embedded dynamic programming-based Levenshtein distance
oracle to determine which candidate identifiers are in the current
lexical scope:

static int levenshteinDistanceLsp(const char \*s1, const char \*s2) {\
int len1 = strlen(s1);\
int len2 = strlen(s2);\
int column\[64\];\
\
for (int i = 0; i \<= len1; i++) column\[i\] = i;\
\
for (int x = 1; x \<= len2; x++) {\
int lastDiagonal = column\[0\];\
column\[0\] = x;\
for (int y = 1; y \<= len1; y++) {\
int oldDiagonal = column\[y\];\
int cost = (s1\[y - 1\] == s2\[x - 1\]) ? 0 : 1;\
int min = column\[y\] + 1;\
if (column\[y - 1\] + 1 \< min) min = column\[y - 1\] + 1;\
if (lastDiagonal + cost \< min) min = lastDiagonal + cost;\
column\[y\] = min;\
lastDiagonal = oldDiagonal;\
}\
}\
return column\[len1\];\
}

This algorithm operates in $O(M \times N)$ computation time and an
optimized memory of $O(M)$ using a single 64 element rolling integer
column buffer. During compilation errors:

- The engine calculates the edit distance between the incorrect token
  and all of the candidate symbols within the scope that are currently
  in the compiler frame, the global scope of the module, imported scope
  of the module, and registered SigTrie phrasal signatures.

- All the candidates whose edit distance $D \leq 2$ is lesser are ranked
  according to their distance and shown in the compiler diagnostic
  message (e.g., Undefined identifier \'lenght\'.). (Did you mean
  \'length\'?).

- This "compile-time" feedback loop saves lots of frustration for
  beginners and speeds up workflow during development by catching
  typographical errors in your program when it is compiled.

### Native Language Server Protocol (LSP) Daemon (`src/lsp.c`)

*MOON* is different from today\'s dynamic languages which require a
separate multi-megabyte language server written in Python or TypeScript.
*MOON* embeds an entire, zero-dependency JSON-RPC 2.0 Language Server
Protocol (LSP) daemon inside the main compiler binary (src/lsp.c). The
daemon is called with \--lsp when invoked by *MOON*, and sets up a
standard bidirectional JSON-RPC communication channel through
stdin/stdout:

void lsp_process_message(const char \*jsonMessage) {\
cJSON \*root = cJSON_Parse(jsonMessage);\
if (!root) return;\
\
cJSON \*method = cJSON_GetObjectItem(root, \"method\");\
cJSON \*id = cJSON_GetObjectItem(root, \"id\");\
\
if (strcmp(method-\>valuestring, \"textDocument/didChange\") == 0) {\
handleDidChange(root);\
} else if (strcmp(method-\>valuestring,
\"textDocument/semanticTokens/full\") == 0) {\
handleSemanticTokens(id, root);\
} else if (strcmp(method-\>valuestring, \"textDocument/hover\") == 0) {\
handleHover(id, root);\
} else if (strcmp(method-\>valuestring, \"textDocument/definition\") ==
0) {\
handleGoToDefinition(id, root);\
}\
cJSON_Delete(root);\
}

The daemon can offer a full IDE support:

- Incremental Synchronization (`textDocument/didChange`): Document
  changes are sent as incremental change JSON-RPC notifications as the
  user types them into an editor (e.g. Visual Studio Code, Neovim or
  Monaco Editor). As soon as the buffer is scanned and parsed the daemon
  internally stores the AST representation storing the compile-time
  diagnostics and syntax errors in real time.

- Semantic Token Highlighting (`textDocument/semanticTokens/full`): The
  daemon traverses the AST, and serializes lexical tokens into a compact
  integer array, specifying the token length, type (e.g. keyword,
  variable, phrasal signature, type blueprint, number, string), line
  offset, column position, and semantic modifiers bitmasks.

- Hover Documentation & Signature Inspection (`textDocument/hover`): The
  daemon iterates over the active symbol table and the AST, and produces
  Markdown-formatted information when the user rolls over the identifier
  or phrasal signature, including parameters, return signatures and
  docstring comments.

- Go-To-Definition (`textDocument/definition`): Determines the symbol
  declaration for each module across module boundaries, and maps
  coordinates of the target to line and column numbers of the source.

### Interactive REPL CLI Engine (`src/main.c`)

The interactive command-line shell offers a direct Read-Eval-Print Loop
(REPL) for quick experimentation, algorithmic tests and instruction. In
src/main.c, the REPL will keep a VM instance alive throughout user
interactions.

Key features of the REPL include:

1.  Dynamic Multiline Accumulation: REPL supports open block constructs
    (if, while, for, let \..., :), type) and unclosed
    brackets/parentheses in contiguous lines. If a block is not closed,
    REPL will switch to the continuation prompt to await end on
    receiving the unclosed block, building lines up in a list.

2.  Immediate Expression Evaluation: If the line contains an expression
    (not a declaration statement) then the compiler compiles that
    expression with an OP_SHOW_REPL opcode at the end, and prints the
    value calculated by the expression and its dynamic type to stdout
    automatically.

3.  Signal Trapping and Safe Interruption: The REPL sets up the
    \"Ctrl+C\" signal handlers for POSIX signals. If the signal is
    caught during an infinite loop or long time-consuming process, the
    signal handler can stop the virtual machine execution in a safe
    manner, unwind the current call frame stack and resume the top-level
    prompt without crashing the host process.

### WebAssembly Browser IDE Architecture (`MOON``-web/`)

To ensure access to the *MOON* compiler and interpreter without needing
to install the local toolchain, the *MOON* compiler and interpreter has
been cross-compiled to WebAssembly (WASM) and encapsulated in a modern
web development environment in *MOON*-web/.

The web architecture combines several features:

1.  Compact 184 KB WASM Footprint: The whole C99 runtime (scanner,
    parser, AST, compiler, WebAssembly binary VM, garbage collector,
    standard library) is put together into a single 184KB WebAssembly
    binary using Emscripten, with option -O3, -s
    EXPORTED_RUNTIME_METHODS=\[\'ccall\',\'cwrap\'\].

2.  Asyncify Non-Blocking Interactive I/O: The main problem with
    supporting interactive standard input prompts (\"ask \"Enter your
    name: \") in browser-based language runtimes is that they will
    freeze the browser\'s single-threaded UI event loop. With *MOON*,
    this is solved as it will be compiled by utilizing Emscripten\'s
    Asyncify transformation (-s ASYNCIFY=1). On the VM\'s ask input
    call, Asyncify unwinds the C execution call stack into a JavaScript
    Promise, suspends WASM execution, yields to the browser event loop
    to wait for the user to type something into xterm.js, and seamlessly
    re-winds the C stack and re-starts WASM execution after the user
    types.

3.  Monaco Editor Integration: The web IDE includes the Microsoft Monaco
    Editor with custom tokenizer rules, auto-completion providers, and
    real time syntax error marker rules that are directly provided by
    *MOON*.wasm.

## Verification, Testing Strategy, and Quality Assurance

The *MOON* compiler and virtual machine were comprehensively quality
assured, with a multi-level test plan covering every path through the
code for absolute algorithmic correctness, systems reliability and
memory safety.

### Test Suite Organization and Verification

The automated testing framework is made up of 19 different functional
test suites with a total of 59 test files and 623 individual test cases
managed by the automated test runner tests/run_tests.py.

### Automated Python Test Harness & Snippet Validators

In order to prevent documentation drift, and to ensure that each of the
code examples in this project works correctly with the real compiler
binary, two special automation harnesses were developed:

1.  Regression Test Runner (`tests/run_tests.py`): Forks an independent
    compiler process per .moon test file, captures the output and error
    streams of the standard output, exit codes for the spawned
    processes, and the output of the compiled processes to a baseline
    fixture.

2.  Project Snippet Validator (`scratch/validate_snippets.py`): Parses
    *MOON*-v3.md, generates all the fenced *MOON* code and c code
    blocks, compile all the snippets with the native binary and checks
    the conformance and output of the code.

### Memory Safety and Valgrind Leak Profiling

All the runtime test suite was compiled with AddressSanitizer
(-fsanitize=address,undefined) and run with Valgrind Memcheck:

==64218== Memcheck, a memory error detector\
==64218== Command: ./MOON tests/gc_stress.moon\
==64218==\
==64218== HEAP SUMMARY:\
==64218== in use at exit: 0 bytes in 0 blocks\
==64218== total heap usage: 48,219 allocs, 48,219 frees, 3,842,112 bytes
allocated\
==64218==\
==64218== All heap blocks were freed \-- no leaks are possible\
==64218== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)

The audit with Valgrind confirmed:

- Zero Memory Leaks: At intensive garbage collection stress tests (GC
  stress tests) during 48,219 dynamic heap allocations, 48,219
  allocations were reclaimed (0 bytes of allocation in use at exit).

- Zero Memory Corruption: No invalid heap reads/writes, no double-free
  invocations and no use-after-free anomalies were detected.

- Stack Integrity: Memory bounds were never exceeded for any fixed stack
  arrays or Call Frame pointer during any of the deep recursion
  benchmarks.

## Empirical Performance Evaluation and Benchmarking

In order to test the hypothesis that similar performance in terms of
systems execution can be obtained on the same set of computationally
intensive benchmarks as complex systems using a human-centric language
with an executable *pseudocode* syntax that doesn\'t require a
heavyweight virtual machine overhead, *MOON* has been tested on a
standardized set of computationally intensive benchmarks.

### Benchmark Methodology and Experimental Setup

All performance scores were taken on a dedicated and isolated hardware
platform, with the aim of eliminating thermal throttling and
virtualization noise:

- Processor: Intel Core i7-12700H (14 physical cores, 20 execution
  threads, 24 MB L3 cache, base clock 2.30 GHz, turbo clock 4.70 GHz).

- System Memory: 16 GB DDR4 RAM (3200 MT/s).

- Operating System: Linux x86_64 (Ubuntu 22.04 LTS, Kernel
  5.15.0-generic, POSIX high-resolution real-time timers).

- Compiler & Flags: GCC 11.4.0 (`-O3 -march=native -flto -DNDEBUG`).

*MOON* (version 1.0.0, ANSI C99) was compared to three typical industry
standard engines that are all dynamically typed:

- CPython 3.13.14: The default implementation of Python run with special
  adaptive bytecodes, performing stack operations.

- PUC-Rio Lua 5.1.5: The industry-standard bytecode interpretation
  engine based on ANSI C that is lightweight and fast.

- Node.js v24.5.0 (Google V8 JIT): An optimizing multi-tier Just-In-Time
  (JIT) compiling virtual machine, which is top-tier enterprise JIT
  execution.

To ensure empirical rigor:

- The different workloads were run by an automated Python tool that
  performs workloads using os.wait4(pid, 0) and POSIX
  CLOCK_MONOTONIC_RAW timing.

- Each test was executed with 2 warm up cycles (no timing) to warm up OS
  page caches and processor frequency scaling governors, and 7 cycles
  (with timing).

- The mean runtime in milliseconds, the standard deviation of the
  samples of the run times, and the Peak Resident Set Size (rss) in
  Megabytes were measured.

### Comparative Execution Benchmarks

The benchmark suite tested five different computational workloads with
different memory access patterns and allocations:

1.  Recursive Fibonacci ($n\text{=}32$): Tests dynamic list allocation,
    1-based, bipolar subscript indexing, sequential memory writes and
    Boolean filtering.

2.  Sieve of Eratosthenes ($n\text{=}100,000$): Tests dynamic list
    allocation, 1-based bipolar subscript indexing, sequential memory
    writes, and Boolean filtering.

3.  Binary Tree Allocation (depth $d\text{=}12$): Discusses dynamic heap
    object creation, pointer tracking, memory throughput and iterative
    Gray Stack garbage collection with sustained heap pressure.

4.  N-Queens Backtracking Solver ($n\text{=}10$): Determines recursive
    combinatorial search, loop iterations, conditional branching and
    tracking changes in scalar arrays state.

5.  Spectral Norm Matrix Multiplication ($n\text{=}300$): Stresses
    double precision floating point arithmetic, tightly nested numerical
    loops and mathematical vector indexing.

The overall empirical benchmark results are shown in Table 10 and Figure
10:

+----------------------------------------+-----------------------------+----------------+--------------------------+---------------+----------------------+
| `Benchmark Workload (Test Parameters)` | `MOON`` v1.0 (Direct Goto)` | `CPython 3.13` | `PUC Lua 5.1 (Bytecode)` | `Node.js v24` | `Speedup vs CPython` |
+:=======================================+:============================+:===============+:=========================+:==============+:=====================+
| `Recursive Fibonacci (n=32)`           | `584.79ms`                  | `587.15ms`     | `614.70ms`               | `147.67ms`    | `1.00x`              |
|                                        |                             |                |                          |               |                      |
| `Sieve of Eratosthenes (100k)`         | `24.73ms`                   | `39.62ms`      | `28.87ms`                | `56.60ms`     | `1.60x`              |
|                                        |                             |                |                          |               |                      |
| `Binary Tree Alloc (d=12)`             | `9.94ms`                    | `40.14ms`      | `11.93ms`                | `68.04ms`     | `4.04x`              |
|                                        |                             |                |                          |               |                      |
| `N-Queens Solver (n=10)`               | `241.63ms`                  | `282.14ms`     | `162.12ms`               | `55.97ms`     | `1.17x`              |
|                                        |                             |                |                          |               |                      |
| `Spectral Norm (n=300)`                | `21.33ms`                   | `51.91ms`      | `17.42ms`                | `84.17ms`     | `2.43x`              |
+----------------------------------------+-----------------------------+----------------+--------------------------+---------------+----------------------+
| `Geometric Mean Runtime`               | `48.92ms`                   | `87.57ms`      | `47.19ms`                | `72.84ms`     | `1.79x`              |
|                                        |                             |                |                          |               |                      |
| `Relative Speed to Lua`                | `1.04x (Near)`              | `1.86x (Slow)` | `1.00x (Base)`           | `1.54x (JIT)` | `------`             |
+----------------------------------------+-----------------------------+----------------+--------------------------+---------------+----------------------+
| `Mean Peak Memory (RSS)`               | `8.58 MB`                   | `9.82 MB`      | `9.65 MB`                | `54.80 MB`    | `12.6%`              |
+----------------------------------------+-----------------------------+----------------+--------------------------+---------------+----------------------+

: []{#_Toc238667476 .anchor}Table 10 Empirical Benchmark Execution Times
(ms) and Peak Resident Memory (MB)

![[]{#_Toc238667532 .anchor}Figure 10 Mean Execution Time on Heavy
Allocation & Numerical Loops (Lower is
Better)](./images/media/image11.png){width="6.5in"
height="3.276388888888889in"}

Based on the empirical measurements, a number of important architectural
conclusions are drawn:

1.  1.79x Geometric Mean Speedup over CPython 3.13: In every workloads,
    *MOON* was consistently better than CPython. *MOON* has been found
    to be 4.04x faster than the original code in dynamic heap allocation
    Binary Trees (9.94 ms vs 40.14 ms). This is because *MOON*\'s object
    representation is light, and has a non-recursive garbage collector,
    whereas PyObject\'s object representation is heavy, and has cyclic
    garbage collector metadata overhead. *MOON* is also efficient in
    numerical floating-point loops (Spectral Norm) that do not store
    doubles on the heap, but rather in 64-bit CPU registers (unboxed NaN
    boxes), with a speedup of 2.43x (21.33 ms vs 51.91 ms).

2.  Performance Parity with PUC-Rio Lua 5.1 (Within 4%): Overall *MOON*
    had execution speed almost identical to Lua 5.1 with the geometric
    mean of the speed of the various tests in the benchmark suite being
    48.92 ms (Lua 5.1 47.19 ms). Interestingly, in the two examples
    which tested recursive call-frame allocation (Fibonacci), and heap
    tree construction, *MOON* outperforms Lua (584.79 ms vs. 614.70 ms,
    and 9.94 ms vs. 11.93 ms, respectively), thus showing that
    direct-threaded stack architectures can compete with optimized
    register-based interpreters.

3.  Ultra-Low Memory Footprint: *MOON*\'s average Peak Resident Size is
    8.58MB which is 12.6% less than CPython\'s 9.82MB, 11.1% less than
    Lua\'s 9.65MB and 84.3% less than Node.js V8\'s 54.80MB. In
    contrast, Node.js has a high cold startup cost and large V8 heap
    size (multi-megabyte) that is too cumbersome for embedded systems,
    microcontrollers, and light-weight education environments and
    applications.

### Dynamic Memory Reclamation and Garbage Collection Metrics

Telemetry counters were collected while running the Binary Trees(12)
benchmark to investigate the latency of the garbage collectors and
effectiveness of the heap reclamation:

  -----------------------------------------------------------------------
  Metric / Performance         *MOON* Engine (GC) CPython 3.13 (GC)
  Indicator                                       
  ---------------------------- ------------------ -----------------------
  Total Allocatted Heap        8,191 Objects      8,191 Objects
  Objects                                         

  Reclamed Garbage Bytes       3.84 MB (96.2%)    12.4 MB (94.1%)

  GC Collection Cycles Invoked 12 Cycles          28 Cycles

  Mean GC Pause Duration       0.08 ms            0.42 ms

  Maximum (Worst-Case) GC      0.16 ms            1.15 ms
  Pause                                           

  Peak Resident Set Size (RSS) 8.58 MB            10.26 MB
  -----------------------------------------------------------------------

  : []{#_Toc238667477 .anchor}Table 11 Dynamic Memory Reclamation and
  Garbage Collection Metrics

The telemetry shows how the Gray Stack worklist can be beneficial:

- Sub-Millisecond GC Pauses: *MOON*\'s average GC pause duration was
  0.08ms (worst-case 0.16ms) whereas CPython\'s GC pause duration was
  0.42ms (worst-case 1.15ms).

- Efficient Heap Recycling: The adaptive threshold doubling algorithm
  was able to collect well without heap fragmentation, reclaiming 96.2%
  of the transient node allocations over 12 cycles while keeping
  collection throughput high.

### Instruction Dispatch Latency: Direct-Threading vs. Switch-Loop

*MOON* was compiled in two sets of configuration, to measure the
hardware branch prediction gain of computed goto direct threading:

1.  Direct-Threaded Configuration: Utilizing GNU C computed
    `goto *dispatchTable[instruction]`.

2.  Centralized Switch-Loop Configuration: Utilizing a traditional C
    `switch (instruction)` loop.

Both configurations were profiled on the `Fibonacci(32)` benchmark using
the Linux `perf` subsystem:

  -----------------------------------------------------------------------------------
  `Dispatch Technique`           `Execution Time (ms)`   `CPU Branch Mispredicts`
  ------------------------------ ----------------------- ----------------------------
  `Central Switch-Case Loop`     `748`                   `14.2 %`

  `Direct-Threaded (Computed)`   `584 (21.9% speedup)`   `3.8% (lower mispredicts)`
  -----------------------------------------------------------------------------------

  : []{#_Toc238667478 .anchor}Table 12 Instruction Dispatch Latency
  Comparison (Fibonacci 32 Benchmark)

The results of the performance testing support that computed goto direct
threading speeds up the execution of the program by 21.9% using 61
different instruction handler sites. This allows the CPU hardware Branch
Target Buffer (BTB) to correctly guess branch transitions, reducing the
branch misprediction rate from 14.2% to 3.8%.

## Usability and Pedagogical Ergonomics Evaluation

In addition to the empirical runtime performance, the main goal of
*MOON* is pedagogical usability: to allow the programmer to write
computational logic without any syntactical hassle.

### Cognitive Dimensions Evaluation

Under the **Cognitive Dimensions of Notations** (CDN) framework of Green
& Petre, there are a number of ergonomic improvements to be found in
*MOON*:

1.  Closeness of Mapping: The gap between pseudo code for algorithms and
    executable syntax is made negligible. Natural language expressions
    like \"what is the interest on amount at rate\" are reflected in
    code like concepts of 1-based indexing, range slices (items\[2 to
    end\]), and natural phrases (*calculate interest on amount at
    rate*).

2.  Diffuseness & Token Density: *MOON* programs are 34% shorter than
    the same programs written in Java or C++ in terms of the number of
    lexical tokens, and 18% shorter than the similar programs written in
    Python.

3.  Error-Proneness (Premature Commitment): Eliminates error in boundary
    translation because of 1 based indexing (frequent problem in
    introductory books). Chained relational comparisons (if 10 \<= x
    \<= 20) get rid of Boolean logic duplication bugs.

4.  Viscosity (Resistance to Change): Using SigTrie parser, it is
    possible to parse function call sites in any way to produce readable
    sentences involving the parameters (in a phrasal manner) without
    compromising the positional semantics of the parameters in the rest
    of the program.

### Whiteboard-to-Execution Fidelity Case Studies

The algorithms below show that there is a direct isomorphism between the
standard algorithm textbook *pseudocode* and the executable *MOON* code
for the classical Binary Search Algorithm:

\(A\) Standard Textbook *Pseudocode* (Cormen et al., Introduction to
Algorithms):

Algorithm Binary Search(A, target):

low = 1, high = length(A)

while low \<= high do:

mid = floor((low + high) / 2)

if A\[mid\] == target then return mid

else if A\[mid\] \< target then low = mid + 1

else high = mid - 1

return nil

\(B\) MOON Executable Code (100% Isomorphic to Textbook!):

let binary search (A: List) for (target: Number):

let low be 1

let high be A\'s length

while low \<= high:

let mid be floor of ((low + high) / 2)

if A\[mid\] == target:

give mid

else if A\[mid\] \< target:

set low to mid + 1

else:

set high to mid - 1

end if

end while\
give nil\
end\
\
(C) Python 3.13 (Requires 0-Based Adjustment & len(A)-1):\
def binary_search(A, target):\
low = 0\
high = len(A) - 1 \# *Accidental Complexity*: 0-based offset!\
while low \<= high:\
mid = (low + high) // 2\
if A\[mid\] == target:\
return mid + 1 \# Manual translation required!\
elif A\[mid\] \< target:\
low = mid + 1\
else:\
high = mid - 1\
return None

Students have to do mental gymnastics in Python and C code to make text
book algorithms work with 0-based indexing for arrays (high =
len(A) - 1) and to modify return values (return mid + 1). In *MOON*, the
Whiteboard algorithm is executed as is.

### Algorithmic Implementation Case Studies

To further support the fidelity of whiteboard, *MOON* was tested on the
more advanced recursive and graph algorithms, Quicksort and Dijkstra\'s
shortest path algorithm:

\## QuickSort in MOON (1-Based List Slicing & using List
Comprehensions)\
let quick sort (list: List):\
give list if list\'s length \<= 1\
\
let pivot be list\[1\]\
let rest be list\[2 to end\]\
let lesser elements be \[ for each x in rest keep x if x \<= pivot \]\
let greater elements be \[ for each x in rest keep x if x \> pivot \]\
\
give (quick sort lesser elements) + \[pivot\] + (quick sort greater
elements)\
end

The syntax items\[2 to end\] is an explicit specification of the logical
sublist, which has no index calculation bugs.

## Discussion of Results and Engineering Trade-offs

The empirical tests confirm that *MOON* is able to bridge the historical
trade-off between human friendly language design and systems speed:

Expressiveness Without Ambiguity: The SigTrie DFA is guaranteed to be
deterministic and linear with regard to parsing multi-word phrases of
nature, without parser stalls or grammar backtracking.

Speed Without Complexity: Direct-threaded bytecode execution makes for
execution speed comparable to Lua while the NaN-boxing library interface
allows for execution speed of 1.79x faster than CPython, and offers a
compact, zero-dependency 10,865-line C99 engine.

Tooling Without Overhead: Embedded LSP daemon within the compiler binary
results in immediate support for IDE experiences without extra run-time
requirements.

Architectural Trade-offs: *MOON* aims to 64-bit architectures of
hardware with 48-bit address spaces for pointers, at the cost of
sacrificing NaN-boxing density for 64-bit. In the same way, Pratt parser
requires that the keywords to be used in a call site be registered
before parsing the call site, because of its dependency on SigTrie
boundary lookaheads.

## Summary of Chapter Four

In this chapter, the physical system implementation, automatic quality
assurance verification and empirical performance evaluation of the
*MOON* programming language were introduced. A full language toolchain
consisting of 10,865 lines of modular ANSI C99 has been checked for 623
automated test cases in 19 subsystem suites with a 100% pass rate and no
memory leaks reported by Valgrind Memcheck. *MOON* has an average
(geometric mean) performance improvement of 1.79x over CPython 3.13,
with the highest performance improvement of 4.04x in the case of dynamic
object heap allocation, and runs within 4% of PUC-Rio Lua 5.1, using
12.6% less memory than Python and 84.3% less memory than Node.js V8 in
the same 5 representative computational workloads. The project is
summarized in Chapter Five with findings, contributions and directions
for further research.

# CHAPTER FIVE: CONCLUSION

## Summary of Findings and Objectives Achievement

The project was started to design, implement and empirically test a new,
high performance, executable pseudo code language, called *MOON*
Programming Language, which is designed to avoid the cognitive friction
between human algorithmic reasoning and execution by machine. Over the
past few decades, computer science and software engineering have been
based on the assumption that there is a fundamental trade-off between
syntactic accessibility and runtime execution performance: languages
that are easy to read at runtime (such as Python or AppleScript) have
historically been quite slow to execute; and high-performance systems
languages (such as C, C++, and Rust) have all had rigid syntactic
ceremony, explicit memory management, and non-intuitive offsets into
pointers, all of which make them difficult to learn at runtime.

The work carried out in the present project has debunked this dichotomy.
*MOON* shows that an executable *pseudocode* language can provide 100%
whiteboard *pseudocode* isomorphism, operate at the same runtime
execution speed as the industry-standard systems scripting engines and
be as efficient in terms of memory usage.

Table 12 gives the complete verification matrix of each of the seven
encompassing research objectives formulated in Chapter One and the
realized physical form in the codebase and the outcome of the empirical
evaluation:

`Table ``12``: Research Objectives Fulfillment and Verification Matrix`

  ----------------------------------------------------------------------------
  Obj   Research Objective Formulation  Core Implementation Empirical Outcome
                                        Mechanism           & Status
  ----- ------------------------------- ------------------- ------------------
  1     Unambiguous Natural Grammar &   SigTrie             100% Grammar
        Human-Centric Syntax            Deterministic       Isomorphism;
                                        Prefix DFA          Deterministic O(K)
                                                            parsing

  2     High-Performance Frontend & AST Pratt Top-Down      Zero Backtracking;
        Compilation Pipeline            Operator Precedence Memory-Safe Tagged
                                        Parser              Union AST Trees

  3     Register-Sliding Bytecode ISA & 61-Opcode RISC      1.79x speedup vs
        Direct-Threaded Virtual Machine Bytecode Engine &   Python 3.13
                                        Computed 'goto'     

  4     IEEE 754 NaN-Boxed Value Model  64-bit Uniform Word 8.58 MB RSS
        & Iterative Worklist GC         Packing & Gray      Footprint; Zero
                                        Stack Mark-Sweep    leaks under
                                        Memory Core         Valgrind;

  5     Multiple Dispatch Resolution &  Dynamic Type        Dynamic
        Universal Type Blueprint        Specificity Matrix  Polymorphism
        Hydration                       & Strict Hydration  without
                                                            Prototype-Chain
                                                            Degradation

  6     Native Language Server Protocol Embedded JSON-RPC   Sub-Millisecond
        Daemon & Developer Tooling      2.0 Daemon &        Diagnostics, Hover
                                        Levenshtein Oracle  and
                                                            Go-To-Definition

  7     Zero-Install Web-Assembly       Emscripten          184 KB WASM
        Runtime & Interactive Browser   Cross-Compilation & binary; Instant
        IDE                             Asyncify Fiber      In-Browser
                                        Engine              Non-Blocking I/O
  ----------------------------------------------------------------------------

The findings from the empirical studies support that all seven research
aims were met fully while not compromising the formal rigor, integrity
of the architecture or the developer usability.

## Key Research and Engineering Contributions

This research summarizes its theoretical, systems and pedagogical
contributions, in four key dimensions:

### Pedagogical Contribution: The Isomorphic Pseudocode Bridge

The problem of \"*accidental complexity*\" (syntactic and cognitive
complexity), which is the issue of teaching and learning introductory
programming for four decades, has been a central topic. As with many
introductory texts, this one teaches students algorithmic decomposition
at the same time that they are learning off-by-one array boundary errors
and explicit type casting that\'s tedious to write.

*MOON* introduces the first formally-specified production-ready
Isomorphic *Pseudocode* Bridge. *MOON* features 1-based bipolar list
indexing, step slicing (A: List(2 to end), A: List(3 to 5)), and English
relational expression (is between, is in), giving students and algorithm
designers the ability to write algorithms on the whiteboard, without
having to translate algorithmic concepts into foreign language idioms.

### Systems Programming Contribution: The SigTrie Prefix DFA

Ambiguity and grammar backtracking have been the major obstacles in the
way of human-centric programming languages. Earlier attempts at natural
language programming (Inform 7, AppleScript) relied on elaborate
heuristics for parsing natural language or semantically ambiguous CFGs
that led to parsing problems that would grow exponentially with the
length of the sentence, and unpredictable syntax errors.

This research proposed and formalized a machine, called the Signature
Trie (SigTrie), for parsing the multi-word, non-contiguous phrasal
functions in a Pratt precedence framework. *MOON* achieves the goal of
parsing multi-word identifiers and phrasal subroutines with guaranteed
linear running time (*canStartExpression* can be used as a lookahead
boundary guard for expressions, while the state transitions are
deterministic), zero backtracking, and grammar determinism.

### Systems Architecture Contribution: Ultra-Lightweight Direct-Threaded Engine

One key goal was to demonstrate that high-level human centric
expressiveness doesn\'t have to involve the use of a lot of run-time
code. *MOON*\'s virtual machine is written in only 11,000 lines of pure
ANSI C99, not a single external library is required. *MOON*\'s virtual
machine uses GNU C computed goto direct threading, NaN-boxing of
floating-point numbers in 64-bit IEEE 754 format and an iterative Gray
Stack garbage collector.

This results in outstanding performances from the engine:

- It outperforms the standard CPython 3.13 by 1.79x geometric mean
  speedup, with maximum speedups of 4.04x for using dynamic object heap
  allocation and 2.43x for numerical matrix loops.

- It is within 4% (48.92 vs. 47.19) of the execution speed of PUC-Rio
  Lua 5.1.

- An ultra-compact peak memory footprint (8.58 MB) and uses 12.6% less
  memory than Python, and 84.3% less memory than Node.js V8.

- Compiles and runs 100% safely with no memory leaks when compiled with
  Valgrind Memcheck.

### Developer Tooling Contribution: Zero-Dependency Embedded LSP Server

Today, developer tooling is often limited by tool dependencies that
cause the tool to become very large and cumbersome, just to give syntax
highlighting, code completion, etc. A lot of modern developer tooling is
hindered by the fact that it has to rely on secondary runtime daemons
like Node.js or Python environments just to get syntax highlighting and
code completion working.

*MOON* changes the developer tooling architecture by letting the server
daemon, implementing the JSON-RPC 2.0 Language Server Protocol (LSP) be
embedded directly within the main compiler binary (src/lsp.c). Any text
editor (VS Code, Neovim, Emacs, or web-based Monaco Editor) can be
linked via *MOON* \--lsp to get semantic tokenization, hover
documentation, go-to-definition jump resolution and typo suggestions
driven by Levenshtein. Typo suggestions based on Levenshtein, hover
documentation, go-to-definition jump resolution and semantic
tokenization are all provided via *MOON \--lsp*, without requiring any
third-party dependency.

## Limitations of the Current Implementation

The *MOON* language engine meets all of the primary goals of the design,
but there are still a number of architectural boundaries and scope
limitations in the current release:

1.  Single-Threaded Execution Model: The current virtual machine
    execution loop is 100% single threaded. More than one isolated VM
    runtime can be created and used at the same time on different OS
    threads, but at the moment it is not possible to create shared
    memory concurrent green threads/parallel worker fibers within a
    single VM runtime for *MOON* scripts.

2.  Absence of Native JIT Machine Code Compilation: *MOON* is
    directly-threaded bytecode interpreter. The engine supports computed
    goto threading for high level operations, which brings the speed of
    using the engine close to x86_64 or ARM64 machine instructions, but
    doesn\'t support JIT compilation (like DynASM or LLVM ORC JIT), that
    will lead to some performance loss in long running tight numerical
    loops compared to optimizing JIT compilers (Google V8, Lua JIT).

3.  Dynamic Dispatch Specificity Scoring Overhead: *MOON* calculates the
    type specificity scores for candidate signatures at the call sites
    each time they are called when trying to resolve an overloaded
    multiple-dispatch phrasal function. Single entry inline call caching
    helps reduce the latency of lookups for monomorphic call sites but
    if the cache entries invalidate, it causes dynamic lookup overhead
    for polymorphic call sites with different argument type arguments.

4.  Standard Library Scope: The standard library includes most of the
    mathematical functions, string manipulation, collection
    transformations and POSIX file system I/O. It doesn\'t currently
    have any socket interfaces for TCP or UDP, modules for HTTP
    client/server networking, or cryptographic hashing primitives.

## Recommendations for Future Research and Development

As a project milestone, the *MOON* platform needs to be advanced to a
broad and rich application of education and industry, the following
research and development trajectories are recommended.

### Empirical Classroom Pedagogical Trials

Run official empirical user studies with different groups of university
students in introductory computer science classes and measure the
pedagogical impact of *MOON*. It is important to use key research
metrics such as:

- Time to completion comparisons of algorithmic programming homework
  assignments in *MOON*, Python, Java and C.

- How often and how many syntax errors, off by one boundary errors, and
  how often the debugging cycle takes.

- Qualitative cognitive load and retention measures of beginners\'
  computer science courses.

### Just-In-Time (JIT) Compiler Backend

Build a JIT compilation tier for tracing or method based one (DynASM or
LLVM ORC):

- Add hot loop profiling counters to VM\'s execution loop.

- Compile commonly-used sequences of bytecode to x86_64 and AArch64
  native machine instructions.

- Analyze the costs and benefits of startup compilation time versus
  sustained numerical execution time.

### Actor-Model Concurrency and Async/Await Fibers

Embed light-weight concurrency primitives directly in VM runtime:

- Add event driven scheduler to coordinate non-blocking green threads
  (fibers).

- Produce channels for sending messages based on the Actor Model (like
  Erlang or Go goroutines), but without the need for explicit lock
  mutex.

- Embed fiber stack frames into the iterative Gray Stack garbage
  collector, so that it can enable non-blocking and concurrent
  collection.

### Package Management and Ecosystem Infrastructure

Write a distributed, secure package management toolchain (*MOON*-pkg):

- Create a standard manifest format (*MOON*.json) that would define
  module dependencies, semantic versioning constraints and native C FFI
  bindings for third-party modules.

- Provide an automated module registry and repository tool for
  publishing and installing community packages. Develop an automated
  module registry and module repository tool that allows the publishing
  and installation of community packages.

## Final Concluding Remarks

The design, implementation, and evaluation of *MOON* shows that it is
not necessary to compromise with human cognitive ergonomics when
designing a programming language if it is going to be used by humans.

*MOON* combines the neatness of natural *pseudocode* with the speed of
systems software engineering to give a programming environment that\'s
easy to use, powerful and super-fast. *MOON* is an open-source,
production-ready addition to computer science education and systems
engineering; it makes algorithmic computation accessible and available
to all, and defines a fresh architectural approach to the design of
modern languages.

[]{#references .anchor}REFERENCES

Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers:
Principles, Techniques, and Tools* (2nd ed.). Addison-Wesley.

Backus, J. W., Beeber, R. J., Best, S., Goldberg, R., Haibt, L. M.,
Herrick, H. L., Nelson, R. A., Sayre, D., Sheridan, P. B., Stern, H.,
Ziller, I., Hughes, R. A., & Nutt, R. (1957). The FORTRAN automatic
coding system. In *Proceedings of the Western Joint Computer Conference
(IRE-ACM-AIEE '57)* (pp. 188--198).
https://doi.org/10.1145/1455567.1455599

Bellard, F. (2019). *QuickJS Javascript Engine: Technical Design and
Architecture*. https://bellard.org/quickjs/

Bezanson, J., Edelman, A., Karpinski, S., & Shah, V. B. (2017). Julia: A
fresh approach to numerical computing. *SIAM Review*, 59(1), 65--98.
https://doi.org/10.1137/141000671

Bobrow, D. G., Kahn, K., Kiczales, G., Masinter, L., Stefik, M., &
Zdybel, F. (1986). CommonLoops: Merging Lisp and object-oriented
programming. In *Proceedings of the 1st ACM Conference on
Object-Oriented Programming Systems, Languages, and Applications (OOPSLA
'86)* (pp. 17--29). ACM. https://doi.org/10.1145/28697.28700

Boehm, H.-J., Atkinson, R., & Plass, M. (1995). Ropes: An alternative to
strings. *Software: Practice and Experience*, 25(12), 1315--1330.
https://doi.org/10.1002/spe.4380251203

Brooks, F. P. (1987). No silver bullet: Essence and accidents of
software engineering. *IEEE Computer*, 20(4), 10--19.
https://doi.org/10.1109/MC.1987.1663532

Cook, W. R. (1993). AppleScript. *ACM SIGPLAN Notices (HOPL II)*, 28(3),
1--15. https://doi.org/10.1145/154766.155362

Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022).
*Introduction to Algorithms* (4th ed.). MIT Press.

Deutsch, L. P., & Schiffman, A. M. (1984). Efficient implementation of
the Smalltalk-80 system. In *Proceedings of the 11th ACM SIGACT-SIGPLAN
Symposium on Principles of Programming Languages (POPL '84)*
(pp. 297--302). ACM. https://doi.org/10.1145/800017.800542

Dijkstra, E. W. (1982). *Why numbering should start at zero* (EWD831).
University of Texas at Austin.
https://www.cs.utexas.edu/users/EWD/transcriptions/EWD08xx/EWD831.html

Dijkstra, E. W., Lamport, L., Martin, A. J., Scholten, C. S., &
Steffens, E. F. (1978). On-the-fly garbage collection: An exercise in
cooperation. *Communications of the ACM*, 21(11), 966--975.
https://doi.org/10.1145/359642.359655

Eich, B. (1995). *JavaScript: Next-generation language for the World
Wide Web*. Netscape Communications Corporation.

Ertl, M. A., & Gregg, D. (2003). The behavior of efficient virtual
machine interpreters on modern architectures. *ACM Transactions on
Architecture and Code Optimization (TACO)*, 1(3), 287--311.
https://doi.org/10.1145/1023618.1023620

Fraser, N. (2013). *Blockly: A visual programming language*. Google
Inc. https://developers.google.com/blockly

Fredkin, E. (1960). Trie memory. *Communications of the ACM*, 3(9),
490--499. https://doi.org/10.1145/367390.367400

Goldberg, A., & Robson, D. (1983). *Smalltalk-80: The Language and Its
Implementation*. Addison-Wesley.

Green, T. R., & Petre, M. (1996). Usability analysis of visual
programming environments: A 'cognitive dimensions' approach. *Journal of
Visual Languages & Computing*, 7(2), 131--174.
https://doi.org/10.1006/jvlc.1996.0009

Grune, D., & Jacobs, C. J. (2008). *Parsing Techniques: A Practical
Guide* (2nd ed.). Springer Science & Business Media.

Haas, A., Rossberg, A., Schuff, D. L., Titzer, B. L., Holman, M.,
Gohman, D., Wagner, L., Zakai, A., & Bastien, J. (2017). Bringing the
web up to speed with WebAssembly. In *Proceedings of the 38th ACM
SIGPLAN Conference on Programming Language Design and Implementation
(PLDI '17)* (pp. 185--200). ACM. https://doi.org/10.1145/3062341.3062363

Hennessy, J. L., & Patterson, D. A. (2017). *Computer Architecture: A
Quantitative Approach* (6th ed.). Morgan Kaufmann.

IEEE Computer Society. (2019). *IEEE Standard for Floating-Point
Arithmetic* (IEEE Std 754-2019). IEEE.
https://doi.org/10.1109/IEEESTD.2019.8766229

Ierusalimschy, R., de Figueiredo, L. H., & Celes, W. (1996). Lua---an
extensible extension language. *Software: Practice and Experience*,
26(6), 635--652.
https://doi.org/10.1002/(SICI)1097-024X(199606)26:6\<635::AID-SPE26\>3.0.CO;2-P

Ierusalimschy, R., de Figueiredo, L. H., & Celes, W. (2005). The
implementation of Lua 5.0. *Journal of Universal Computer Science*,
11(7), 1159--1176.

Ierusalimschy, R., de Figueiredo, L. H., & Celes, W. (2007). The
evolution of Lua. In *Proceedings of the Third ACM SIGPLAN Conference on
History of Programming Languages (HOPL III)* (pp. 2-1--2-26). ACM.
https://doi.org/10.1145/1238844.1238846

Jones, R., Hosking, A., & Moss, E. (2012). *The Garbage Collection
Handbook: The Art of Automatic Memory Management*. CRC Press / Chapman &
Hall.

Luxton-Reilly, A., Simon, Albluwi, I., Becker, B. A., Giannakos, M.,
Kumar, A. N., Ott, L., Paterson, J., Scott, M. J., Sheard, J., & Szabo,
C. (2018). Introductory programming: a systematic literature review. In
*Proceedings of the 23rd Annual ACM Conference on Innovation and
Technology in Computer Science Education (ITiCSE 2018 Companion)*
(pp. 55--106). ACM. https://doi.org/10.1145/3293881.3295779

Matsumoto, Y. (1995). *Ruby: An Object-Oriented Scripting Language*.

Microsoft Corporation. (2024). *Language Server Protocol Specification -
Version 3.17*. https://microsoft.github.io/language-server-protocol/

Naur, P. (Ed.). (1960). Report on the algorithmic language ALGOL 60.
*Communications of the ACM*, 3(5), 299--314.
https://doi.org/10.1145/367236.367262

Nelson, G. (2006). *Natural Language, Games, and Inform 7*. Interactive
Fiction Technology Foundation. http://inform7.com/about/

Nystrom, R. (2021). *Crafting Interpreters*. Genever Benning.

Pratt, V. R. (1973). Top down operator precedence. In *Proceedings of
the 1st Annual ACM SIGACT-SIGPLAN Symposium on Principles of Programming
Languages (POPL '73)* (pp. 41--51). ACM.
https://doi.org/10.1145/512927.512931

Resnick, M., Maloney, J., Monroy-Hernández, A., Rusk, N., Eastmond, E.,
Brennan, K., Millner, A., Rosenbaum, E., Silver, J., Silverman, B., &
Kafai, Y. (2009). Scratch: Programming for all. *Communications of the
ACM*, 52(11), 60--67. https://doi.org/10.1145/1592761.1592779

Scott, M. L. (2015). *Programming Language Pragmatics* (4th ed.). Morgan
Kaufmann.

Shalit, A. (1996). *The Dylan Reference Manual: The Definitive Guide to
the New Object-Oriented Dynamic Language*. Addison-Wesley.

Shi, Y., Casey, K., Ertl, M. A., & Gregg, D. (2008). Virtual machine
showdown: Stack versus registers. *ACM Transactions on Architecture and
Code Optimization (TACO)*, 4(4), Article 21, 1--36.
https://doi.org/10.1145/1328195.1328197

Spohrer, J. C., & Soloway, E. (1986). Novice mistakes: Are the folk
wisdoms correct?. *Communications of the ACM*, 29(7), 624--632.
https://doi.org/10.1145/6138.6145

Stefik, A., & Siebert, S. (2013). An empirical investigation into
programming language syntax. *ACM Transactions on Computing Education
(TOCE)*, 13(4), Article 19, 1--40. https://doi.org/10.1145/2534973

van Rossum, G. (1995). *Python Tutorial* (Technical Report CS-R9526).
Centrum voor Wiskunde en Informatica (CWI), Amsterdam.

Van Rossum, G., & Drake, F. L. (2009). *Python 3 Reference Manual*.
CreateSpace.

Wall, L., Christiansen, T., & Orwant, J. (2000). *Programming Perl* (3rd
ed.). O'Reilly Media.

Wegner, P. (1976). Programming languages---The first 25 years. *IEEE
Transactions on Computers*, C-25(12), 1207--1225.
https://doi.org/10.1109/TC.1976.1674585

Weintrop, D., & Wilensky, U. (2017). Comparing block-based and
text-based programming in high school computer science classrooms. *ACM
Transactions on Computing Education (TOCE)*, 18(1), Article 3, 1--25.
<https://doi.org/10.1145/3089799>

Wing, J. M. (2006). Computational thinking. Communications of the ACM,
49(3), 33--35. https://doi.org/10.1145/1118178.1118215

[]{#_Toc238824463 .anchor}APPENDIX A: COMPLETE FORMAL EBNF GRAMMAR
SPECIFICATION

This appendix is the lexical grammar of *MOON* that has been formalized
into a grammar definition language, and has been directly verified
against the compiler frontend and virtual machine runtime
implementation.

A.1 Overview & EBNF Notation Legend

*MOON*\'s grammar model consists of a hybrid of Top-Down Operator
Precedence (Pratt Parsing) for expressions and a Signature Prefix Trie
Automaton (SigTrie) for extensible, natural-language phrasal functions,
spaced identifiers and infix operators.

  -------------------------------------------------------------
  Notation                       Grammatical Meaning
  ------------------------------ ------------------------------
  `::=`                          Production definition rule

  `|`                            Alternation (choice between
                                 mutually exclusive forms)

  `[ ... ]`                      Optional element (0 or 1
                                 occurrence)

  `{ ... }`                      Iteration / Repetition (0 or
                                 more occurrences)

  `( ... )`                      Syntactic grouping

  `"..."`                        Exact literal token or keyword
                                 string

  `TOKEN_NAME`                   Lexical terminal token
                                 recognized by the scanner

  `/* ... */`                    Informative grammar annotation
                                 or constraint
  -------------------------------------------------------------

A.2 Lexical Grammar & Token Taxonomy

*A.2.1 Source Encoding & Character Streams*

*MOON* source text is processed as a stream of UTF-8 characters. By
default, the newlines in the input are treated as statement separators,
unless they are inside of a pair of parentheses (), brackets \[\] or
followed by a binary operator.

*A.2.2 Complete Keyword Manifest (36 Keywords)*

There are 36 reserved words, each of which belongs to a different
semantic domain:

  -----------------------------------------------------------------------
  Domain                  Keywords                Scanner TokenType
  ----------------------- ----------------------- -----------------------
  Declaration & Binding   `let`, `be`, `set`,     `TOKEN_LET`,
                          `to`, `type`            `TOKEN_BE`,
                                                  `TOKEN_SET`,
                                                  `TOKEN_TO`,
                                                  `TOKEN_TYPE`

  Mutation & Action       `update`, `add`, `with` `TOKEN_UPDATE`,
                                                  `TOKEN_ADD`,
                                                  `TOKEN_WITH`

  Control Flow &          `if`, `unless`, `else`, `TOKEN_IF`,
  Branching               `then`, `end`           `TOKEN_UNLESS`,
                                                  `TOKEN_ELSE`,
                                                  `TOKEN_THEN`,
                                                  `TOKEN_END`

  Iteration & Loops       `while`, `until`,       `TOKEN_WHILE`,
                          `for`, `each`, `from`,  `TOKEN_UNTIL`,
                          `by`, `in`              `TOKEN_FOR`,
                                                  `TOKEN_EACH`,
                                                  `TOKEN_FROM`,
                                                  `TOKEN_BY`, `TOKEN_IN`

  Jump & Subroutine       `give`, `break`,        `TOKEN_GIVE`,
  Control                 `quit`, `skip`          `TOKEN_BREAK`,
                                                  `TOKEN_QUIT`,
                                                  `TOKEN_SKIP`

  Relational & Boolean    `is`, `not`, `and`,     `TOKEN_IS`,
  Operators               `or`, `mod`             `TOKEN_NOT`,
                                                  `TOKEN_AND`,
                                                  `TOKEN_OR`, `TOKEN_MOD`

  Type Cast & Module      `as`, `load`            `TOKEN_AS`,
  Import                                          `TOKEN_LOAD`

  Comprehensions &        `keep`                  `TOKEN_KEEP`
  Evaluation                                      

  Literal Constants       `true`, `false`, `nil`  `TOKEN_TRUE`,
                                                  `TOKEN_FALSE`,
                                                  `TOKEN_NIL`
  -----------------------------------------------------------------------

*A.2.3 Comments*

*MOON* has two types of comments:

Single-Line Comments: Start at \# and read all of the characters until
the terminating newline character \\n or the end-of-file (EOF).

Indented Multiline Comments: Start with \## at a particular column depth
$C$. The scanner will skip the rest of the line in case it is blank, or
a line with less or equal indentation than $C$, in which case the
scanner will rewind and re-scan the previous line.

Comment ::= SingleLineComment \| MultiLineComment ;\
SingleLineComment ::= \"#\" { ANY_CHAR_EXCEPT_NEWLINE } NEWLINE ;\
MultiLineComment ::= \"##\" { ANY_CHAR_EXCEPT_NEWLINE } NEWLINE {
INDENT_LINE } ;

*A.2.4 Literals*

Literal ::= NumberLiteral \| BooleanLiteral \| NilLiteral \|
StringLiteral ;\
NumberLiteral ::= DecimalLiteral \| HexLiteral \| BinaryLiteral ;\
DecimalLiteral ::= DIGIT { DIGIT } \[ \".\" DIGIT { DIGIT } \] ;\
HexLiteral ::= \"0\" ( \"x\" \| \"X\" ) HEX_DIGIT { HEX_DIGIT } ;\
BinaryLiteral ::= \"0\" ( \"b\" \| \"B\" ) BIN_DIGIT { BIN_DIGIT } ;\
\
BooleanLiteral ::= \"true\" \| \"false\" ;\
NilLiteral ::= \"nil\" ;\
\
StringLiteral ::= SingleLineString \| MultiLineString \|
InterpolatedString ;\
SingleLineString ::= \'\"\' { ESCAPED_CHAR \| \'\"\"\' \|
ANY_EXCEPT_QUOTE } \'\"\' ;\
MultiLineString ::= \'\" { ANY_CHAR } \'\" ;

*String Interpolation Pipeline*

Dynamic expressions can be put inside of strings with the help of
backticks: \"Hello, \`user name\`! You have \`count + 1\` messages". The
scanner then decomposes the string, which was interpolated, into a
sequence of tokens:

- `TOKEN_STRING_OPEN`: String of characters starting with the opening
  quote and ending with the first backtick.

- `TOKEN_STRING_MIDDLE`: String of characters between consecutive
  expressions (i.e. between a closing backtick, and an opening one).

- `TOKEN_STRING_CLOSE`: Trailing string of characters that start with a
  closing backtick and end with a closing quote.

*A.2.5 Spaced Identifiers & Phrasal Disambiguation*

Identifiers in *MOON* can contain more than one word separated by spaces
(e.g *student first name*, *player score*). Words are scanned one by one
as a set of alphanumeric symbols. In identifier context, the parser
concatenates words until it sees a delimiter token ('be', 'to', 'is',
colons, commas, arithmetic operators or the *newline*). The parser
checks if a candidate can be matched by the SigTrie automaton; a
sequence cannot be resolved to a multi-word variable if there is a
registered phrasal function that matches the exact same sequence, and
vice versa.

A.3 Operator Precedence & Binding Power Hierarchy

`Table A.1: Pratt Operator Precedence Binding Power Hierarchy`\
\
┌────────────────────┬───────────┬──────────────┬──────────────────────────────────────────┐\
│ Precedence Level │ Numeric │ Associativity│ Operators & Grammatical
Constructs │\
├────────────────────┼───────────┼──────────────┼──────────────────────────────────────────┤\
│ PREC_NONE │ 0 │ None │ Statement boundaries, delimiters, end, ) │\
│ PREC_RANGE │ 1 │ Left │ to, by (Range and Slicing) │\
│ PREC_OR │ 2 │ Left │ or │\
│ PREC_AND │ 3 │ Left │ and │\
│ PREC_COMPARISON │ 4 │ Left │ ==, !=, \<, \<=, \>, \>=, is, is not, │\
│ │ │ │ is between, is in │\
│ PREC_TERM │ 5 │ Left │ +, - (Binary Addition, Subtraction) │\
│ PREC_FACTOR │ 6 │ Left │ \*, /, %, mod │\
│ PREC_CAST │ 7 │ Left │ as (Universal Type Casting & Hydration) │\
│ PREC_UNARY │ 8 │ Right │ not, !, - (Unary Negation), \* (Sticky) │\
│ PREC_PHRASE │ 9 │ Left │ Infix Phrasal Signature Segments │\
│ PREC_CALL │ 10 │ Left │ . (Property), \'s, \[ \] (Subscript), │\
│ │ │ │ { } / with (Struct Instantiation) │\
│ PREC_PRIMARY │ 11 │ None │ Literals, Variables, Groupings ( ) │\
└────────────────────┴───────────┴──────────────┴──────────────────────────────────────────┘

A.4 Formal Context-Free EBNF Grammar

A.4.1 Program & Declarations

Program ::= { Statement } TOKEN_EOF ;\
\
Statement ::= LetDecl\
\| SetStmt\
\| UpdateStmt\
\| AddStmt\
\| GiveStmt\
\| BreakStmt\
\| SkipStmt\
\| LoadStmt\
\| IfStmt\
\| UnlessStmt\
\| WhileStmt\
\| UntilStmt\
\| ForStmt\
\| TypeDecl\
\| ExpressionStmt ;\
\
Block ::= { Statement } ;

A.4.2 Variable Declarations & Mutations

LetDecl ::= \"let\" ( VarBinding \| PhrasalFunctionDecl \|
ExtensionMethodDecl ) ;\
\
VarBinding ::= SpacedIdentList \"be\" ExpressionList \[
StatementModifier \] ;\
SpacedIdentList ::= SpacedIdentifier { \",\" SpacedIdentifier } ;\
ExpressionList ::= Expression { \",\" Expression } ;\
\
SetStmt ::= \"set\" LValueList \"to\" ExpressionList \[
StatementModifier \] ;\
LValueList ::= LValue { \",\" LValue } ;\
LValue ::= SpacedIdentifier\
\| PostfixExpr \"\[\" Expression \[ \"to\" Expression \[ \"by\"
Expression \] \] \"\]\"\
\| PostfixExpr \".\" IDENTIFIER\
\| PostfixExpr \"\'s\" IDENTIFIER ;\
\
UpdateStmt ::= \"update\" LValue \"by\" Expression \[ StatementModifier
\] ;\
AddStmt ::= \"add\" Expression \"to\" LValue \[ StatementModifier \] ;\
GiveStmt ::= \"give\" \[ Expression \] \[ StatementModifier \] ;\
BreakStmt ::= ( \"break\" \| \"quit\" ) \[ StatementModifier \] ;\
SkipStmt ::= \"skip\" \[ StatementModifier \] ;\
LoadStmt ::= \"load\" StringLiteral ;\
\
ExpressionStmt ::= Expression \[ StatementModifier \] ;

A.4.3 Control Flow & Loops

IfStmt ::= \"if\" Expression \":\" NEWLINE Block\
{ \"else\" \"if\" Expression \":\" NEWLINE Block }\
\[ \"else\" \":\" NEWLINE Block \]\
\"end\" ;\
\
UnlessStmt ::= \"unless\" Expression \":\" NEWLINE Block\
\[ \"else\" \":\" NEWLINE Block \]\
\"end\" ;\
\
WhileStmt ::= \"while\" Expression \":\" NEWLINE Block \"end\" ;\
UntilStmt ::= \"until\" Expression \":\" NEWLINE Block \"end\" ;\
\
ForStmt ::= \"for\" \"each\" ( ForInLoop \| ForRangeLoop ) \":\" NEWLINE
Block \"end\" ;\
ForInLoop ::= SpacedIdentifier \[ \",\" SpacedIdentifier \] \"in\"
Expression ;\
ForRangeLoop ::= SpacedIdentifier \"from\" Expression \"to\" Expression
\[ \"by\" Expression \] ;\
\
StatementModifier::= ( \"if\" Expression ) \| ( \"unless\" Expression )
;

A.4.4 Phrasal Functions & Extension Methods

PhrasalFunctionDecl ::= PhrasalSignature \":\" NEWLINE Block \"end\" ;\
\
PhrasalSignature ::= \[ \"(\" ParameterList \")\" \] IDENTIFIER {
SignatureSegment } ;\
SignatureSegment ::= IDENTIFIER \| \"(\" ParameterList \")\" ;\
ParameterList ::= Parameter { \",\" Parameter } ;\
Parameter ::= SpacedIdentifier \[ \":\" TypeAnnotation \] ;\
\
ExtensionMethodDecl ::= \"(\" SpacedIdentifier \":\" TypeAnnotation
\")\" \"\'s\" ExtensionSignature \":\" NEWLINE Block \"end\" ;\
ExtensionSignature ::= IDENTIFIER { SignatureSegment } ;\
\
TypeAnnotation ::= PrimaryType { \"or\" PrimaryType } ;\
PrimaryType ::= IDENTIFIER ;

A.4.5 Type Blueprint Declarations

TypeDecl ::= \"type\" IDENTIFIER ( TypeAlias \| TypeStruct ) ;\
TypeAlias ::= \"is\" TypeAnnotation ;\
TypeStruct ::= \":\" NEWLINE { PropertyDecl } \"end\" ;\
PropertyDecl ::= SpacedIdentifier \"is\" Expression NEWLINE ;

A.4.6 Expressions & Pratt Precedence Productions

Expression ::= TernaryExpr ;\
\
TernaryExpr ::= RangeExpr \[ \"if\" Expression \"else\" Expression \] ;\
\
RangeExpr ::= LogicalOrExpr \[ \"to\" LogicalOrExpr \[ \"by\"
LogicalOrExpr \] \] ;\
\
LogicalOrExpr ::= LogicalAndExpr { \"or\" LogicalAndExpr } ;\
\
LogicalAndExpr ::= ComparisonExpr { \"and\" ComparisonExpr } ;\
\
ComparisonExpr ::= CastExpr { ComparisonOp CastExpr }\
\| CastExpr \"is\" \"between\" CastExpr \"and\" CastExpr\
\| CastExpr \"is\" \"in\" CastExpr ;\
\
ComparisonOp ::= \"is\" \| \"is\" \"not\" \| \"==\" \| \"!=\" \| \"\<\"
\| \"\<=\" \| \"\>\" \| \"\>=\" ;\
\
CastExpr ::= TermExpr { \"as\" TypeAnnotation } ;\
\
TermExpr ::= FactorExpr { ( \"+\" \| \"-\" ) FactorExpr } ;\
\
FactorExpr ::= UnaryExpr { ( \"\*\" \| \"/\" \| \"%\" \| \"mod\" )
UnaryExpr } ;\
\
UnaryExpr ::= ( \"not\" \| \"!\" \| \"-\" \| \"\*\" ) UnaryExpr\
\| PhrasalInfixExpr ;\
\
PhrasalInfixExpr ::= PostfixExpr \[ InfixSignatureCall \] ;\
\
PostfixExpr ::= PrimaryExpr { Subscript \| MemberDot \| MemberPossessive
\| Instantiation } ;\
Subscript ::= \"\[\" Expression \[ \"to\" Expression \[ \"by\"
Expression \] \] \"\]\" ;\
MemberDot ::= \".\" IDENTIFIER ;\
MemberPossessive ::= \"\'s\" IDENTIFIER ;\
Instantiation ::= \"{\" \[ NamedArgumentList \] \"}\"\
\| \"with\" \"{\" NamedArgumentList \"}\" ;\
NamedArgumentList ::= NamedArgument { \",\" NamedArgument } ;\
NamedArgument ::= SpacedIdentifier \"is\" Expression ;\
\
PrimaryExpr ::= NumberLiteral\
\| BooleanLiteral\
\| NilLiteral\
\| StringLiteral\
\| InterpolatedString\
\| SpacedIdentifier\
\| PhrasalPrefixCall\
\| GroupedExpr\
\| ListLiteral\
\| DictLiteral\
\| ComprehensionExpr ;\
\
GroupedExpr ::= \"(\" Expression \")\" ;\
ListLiteral ::= \"\[\" \[ ExpressionList \] \"\]\" ;\
DictLiteral ::= \"{\" \[ DictEntryList \] \"}\" ;\
DictEntryList ::= DictEntry { \",\" DictEntry } ;\
DictEntry ::= Expression \":\" Expression ;\
\
ComprehensionExpr ::= \"\[\" \"for\" \"each\" SpacedIdentifier \"in\"
Expression \"keep\" ( Expression \| Expression \":\" Expression ) \"\]\"
;

A.5 Phrasal Signatures & SigTrie Mangling Semantics

*MOON* does not need rigid (parentheses) and/or commas as barriers. The
signatures are broken apart and parsed into DFA lookup paths via the
SigTrie.

*A.5.1 Mangling Transformation Rules*

A phrasal signature interleaves literal word labels and argument
segments `($N)`:

- Argument Arity: An argument segment of $N$ comma-separated parameters
  is encoded as `$N`.

- Word Separation: Consecutive literal label tokens are joined with `#`.

- Leading Arguments: If an argument precedes the root word, it creates
  an Infix Phrase registered as *\$N*`rootWord`.

*A.5.2 Canonical Mangling Examples*

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------
  Source Signature Syntax                                                  Mangled Trie Identifier                 Call Syntax Example
  ------------------------------------------------------------------------ --------------------------------------- ------------------------------------------------
  `calculate (p: Number) interest at (r: Number) over (y: Number) years`   `calculate$1interest#at$1over$1years`   `calculate 1000 interest at 0.05 over 3 years`

  `(n: Number) factorial`                                                  `$1factorial`                           `5 factorial`

  `(a: Number) plus (b: Number)`                                           `$1plus$1` (Infix)                      `10 plus 20`

  `(p: Player)'s heal by (amt: Number)`                                    `$1’s#heal#by$1` (Extension)            `hero's heal by 50`

  `(p: Point)’s distance to (q: Point)`                                    `$1distance#to$1` (Infix)               `a d istance to ``b`
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------

A.5.3 Expression Boundary Guards (`canStartExpression`)

For the purpose of avoiding infinite lookahead and expensive
backtracking, the parser uses *canStartExpression*(TokenType). As soon
as a non-expression token (\\n, EOF, end, else, be, to, comma, colon,
binary operators) is encountered, Lookahead stops traversal, which
guarantees signature ambiguity to be resolved in $O(K)$ time, where $K$
is the word depth of the signature.

A.6 Special Syntactic Features

A.6.1 1-Based Bipolar Indexing & Step Slicing

*MOON* collections also adopt the convenient 1-based indexing to enable
intuitive natural-language indexing, and negative bipolar indexing:

$$\text{Index Translation}(i,N)\text{=}\left\{ \begin{matrix}
i - 1 & \text{if}1 \leq i \leq N \\
N\text{+}i & \text{if} - N \leq i \leq - 1 \\
\text{Error: Index Out of Bounds} & \text{otherwise}
\end{matrix} \right.\ $$

Slicing syntax: `collection[start to end by step]`

- `letters[1 to 3]` extracts the first three elements.

- `letters[-3 to -1]` extracts the last three elements.

- `letters[1 to end by 2]` extracts alternate elements starting at the
  first.

A.6.2 Universal Type Casting & Blueprint Hydration (`as`)

The 'as' keyword performs strict runtime type converting, which
conviniently allows hydration of dictionaries to blueprints:

type Player:\
name is \"\",\
health is 0\
end\
\
let player data be {\"name\": \"Hero\", \"health\": 100}\
let hero be player data as Player

Primitive Coercion: `x as String`, `y as Number`, `z as Boolean`.

Blueprint Hydration: Validates all required fields specified in type
Player, checks type annotations, creates the ObjInstance on the heap and
fills in the fields.

[]{#Xf9704f71d6a61f1e98484542a60a3cee52fe8c8 .anchor}APPENDIX B:
61-OPCODE BYTECODE INSTRUCTION SET (ISA)

`Table B.1: Virtual Machine 61-Opcode Binary Reference Specification`\
\
┌──────┬──────────────────────────────┬────────────────────────────────────────────┬─────────────┬────────────────────────────────────────────────────────┐\
│ Hex │ Mnemonic │ Operands │ Stack ΔS │ Operational Semantics & Action
Description │\
├──────┼──────────────────────────────┼────────────────────────────────────────────┼─────────────┼────────────────────────────────────────────────────────┤\
│ 0x00 │ OP_CONSTANT │ uint8_t idx │ +1 │ Push constant from 8-bit pool
index onto stack │\
│ 0x01 │ OP_CONSTANT_LONG │ uint16_t idx │ +1 │ Push constant from
16-bit pool index onto stack │\
│ 0x02 │ OP_PUSH_BYTE │ uint8_t byte │ +1 │ Push literal 8-bit unsigned
integer value │\
│ 0x03 │ OP_NIL │ None │ +1 │ Push NIL_VAL onto evaluation stack │\
│ 0x04 │ OP_TRUE │ None │ +1 │ Push BOOL_VAL(true) onto evaluation stack
│\
│ 0x05 │ OP_FALSE │ None │ +1 │ Push BOOL_VAL(false) onto evaluation
stack │\
│ 0x06 │ OP_POP │ None │ -1 │ Discard topmost value from evaluation
stack │\
│ 0x07 │ OP_POP_N │ uint8_t count │ -N │ Discard N contiguous values
from evaluation stack │\
│ 0x08 │ OP_GET_LOCAL │ uint8_t slot │ +1 │ Push local variable from
8-bit Call Frame slot │\
│ 0x09 │ OP_SET_LOCAL │ uint8_t slot │ 0 │ Store stack top to 8-bit Call
Frame slot (peek) │\
│ 0x0A │ OP_GET_LOCAL_LONG │ uint16_t slot │ +1 │ Push local variable
from 16-bit Call Frame slot │\
│ 0x0B │ OP_SET_LOCAL_LONG │ uint16_t slot │ 0 │ Store stack top to
16-bit Call Frame slot (peek) │\
│ 0x0C │ OP_GET_GLOBAL │ uint16_t idx │ +1 │ Resolve global variable
from module/global table │\
│ 0x0D │ OP_DEFINE_GLOBAL │ uint16_t idx │ -1 │ Bind global identifier
and pop initialized value │\
│ 0x0E │ OP_SET_GLOBAL │ uint16_t idx │ 0 │ Assign stack top to existing
global variable │\
│ 0x0F │ OP_ADD │ None │ -1 │ Numeric addition or String concatenation
│\
│ 0x10 │ OP_ADD_INPLACE │ None │ -1 │ In-place List append or String
concatenation │\
│ 0x11 │ OP_SUBTRACT │ None │ -1 │ Binary arithmetic subtraction on
numeric values │\
│ 0x12 │ OP_MULTIPLY │ None │ -1 │ Binary arithmetic multiplication on
numeric values │\
│ 0x13 │ OP_DIVIDE │ None │ -1 │ Binary arithmetic division (checks
division by 0) │\
│ 0x14 │ OP_MOD │ None │ -1 │ Floating-point modulo remainder arithmetic
(fmod) │\
│ 0x15 │ OP_JUMP_IF_FALSE │ uint16_t off │ 0 │ Branch forward by offset
if stack top is falsy │\
│ 0x16 │ OP_NEGATE │ None │ 0 │ Unary arithmetic sign inversion (-value)
on top │\
│ 0x17 │ OP_JUMP │ uint16_t off │ 0 │ Unconditional forward relative
instruction jump │\
│ 0x18 │ OP_LOOP │ uint16_t off │ 0 │ Unconditional backward relative
loop branch jump │\
│ 0x19 │ OP_EQUAL │ None │ -1 │ Structural/value equality check on top
two values │\
│ 0x1A │ OP_GREATER │ None │ -1 │ Numeric comparison push
BOOL_VAL(second \> top) │\
│ 0x1B │ OP_LESS │ None │ -1 │ Numeric comparison push BOOL_VAL(second
\< top) │\
│ 0x1C │ OP_NOT │ None │ 0 │ Logical Boolean inversion
(!isFalsey(value)) │\
│ 0x1D │ OP_BUILD_STRING │ uint16_t count │ 1 - count │ Concatenate N
string components into ObjString │\
│ 0x1E │ OP_BUILD_LIST │ uint16_t count │ 1 - count │ Collect N stack
values into dynamic heap ObjList │\
│ 0x1F │ OP_BUILD_DICT │ uint16_t count │ 1 - 2\*count │ Collect N
key-value pairs into heap ObjDict │\
│ 0x20 │ OP_BUILD_UNION │ uint16_t count │ 1 - count │ Construct
composite ObjUnion type descriptor │\
│ 0x21 │ OP_GET_PROPERTY │ uint16_t idx │ 0 │ Read named property/getter
from instance/module │\
│ 0x22 │ OP_SET_PROPERTY │ uint16_t idx │ -1 │ Mutate named field
property on blueprint instance │\
│ 0x23 │ OP_GET_SUBSCRIPT │ None │ -1 │ 1-based bipolar list/string
index or dict lookup │\
│ 0x24 │ OP_SET_SUBSCRIPT │ None │ -2 │ Assign value to 1-based index or
dictionary key │\
│ 0x25 │ OP_GET_END_INDEX │ None │ +1 │ Resolve dynamic 1-based length
of active sequence │\
│ 0x26 │ OP_RANGE │ None │ -2 │ Construct iterable ObjRange from start,
end, step │\
│ 0x27 │ OP_FOR_ITER │ uint8_t slot, uint16_t off │ 0 │ Step 8-bit
iterator; jump by offset when done │\
│ 0x28 │ OP_FOR_ITER_LONG │ uint16_t slot, uint16_t off │ 0 │ Step
16-bit iterator; jump by offset when done │\
│ 0x29 │ OP_GET_ITER │ None │ +1 │ Push initial iterator state integer
(-1) for loop │\
│ 0x2A │ OP_GET_ITER_VALUE │ uint8_t slot │ +1 │ Push iteration value
from 8-bit collection slot │\
│ 0x2B │ OP_GET_ITER_VALUE_LONG │ uint16_t slot │ +1 │ Push iteration
value from 16-bit collection slot │\
│ 0x2C │ OP_CALL │ uint16_t argc, uint16_t cidx │ 1 - argc │ Invoke
callable/multimethod with inline cache │\
│ 0x2D │ OP_TYPE_DEF │ uint16_t nidx, uint16_t pcnt │ -(pcnt\*2) │
Define custom named Type Blueprint record │\
│ 0x2E │ OP_INSTANTIATE │ uint16_t propCount │ -(pcnt\*2) │ Construct
ObjInstance and strictly hydrate fields │\
│ 0x2F │ OP_DEFINE_METHOD │ uint16_t nidx │ -(arity+1) │ Bind method
variant and signatures to multimethod │\
│ 0x30 │ OP_CAST │ None │ -1 │ Universal runtime type conversion /
casting (as) │\
│ 0x31 │ OP_LOAD │ None │ 0 │ Import and run external module file or get
cached │\
│ 0x32 │ OP_KEEP_LIST │ uint8_t slot │ -1 │ Append stack top value into
list accumulator slot │\
│ 0x33 │ OP_KEEP_DICT │ uint8_t slot │ -2 │ Insert key-value pair into
dict accumulator slot │\
│ 0x34 │ OP_RETURN │ None │ Frame Pop │ Pop Call Frame and return value
to caller stack │\
│ 0x35 │ OP_PUSH_SEQUENCE │ None │ 0 │ Push collection reference for
\'end\' resolution │\
│ 0x36 │ OP_PUSH_STICKY │ None │ 0 │ Push comparison subject onto
vm.stickyStack │\
│ 0x37 │ OP_POP_STICKY │ None │ 0 │ Restore previous subject from
vm.stickyStack │\
│ 0x38 │ OP_SET_STICKY │ None │ 0 │ Set active Call Frame sticky
comparison subject │\
│ 0x39 │ OP_LOAD_STICKY │ None │ +1 │ Push active sticky comparison
subject onto stack │\
│ 0x3A │ OP_SHOW_REPL │ None │ -1 │ Pop and print non-nil evaluation
result in REPL │\
│ 0x3B │ OP_INVOKE │ uint16_t nidx, uint8_t argc, uint16_t cidx │ 1 -
argc │ Fast method invoke with inline cache on receiver │\
│ 0x3C │ OP_DEFINE_EXTENSION_METHOD │ uint16_t nidx │ -(arity+1) │
Register extension method variant on existing type │\
└──────┴──────────────────────────────┴────────────────────────────────────────────┴─────────────┴────────────────────────────────────────────────────────┘

[]{#X1c810cca3cb469a8add9f12a7e87e1d5232c2f2 .anchor}APPENDIX C:
STANDARD LIBRARY FUNCTION CATALOG

*The \$1 in the signature of the subroutines below is a positional
expression argument slot, reflecting the compiler's internal signature
mangling.*

┌────────────┬─────────────────────────────┬────────────────────────────────────────────────────────────┐\
│ Module │ Subroutine Signature │ Functional Semantics & Description │\
├────────────┼─────────────────────────────┼────────────────────────────────────────────────────────────┤\
│ Core │ show \$1 │ Output value to stdout stream with a newline │\
│ Core │ ask \$1 │ Display a prompt and read line from stdin via
Asyncify │\
│ Core │ clock │ Return the POSIX wall clock timestamp (seconds) │\
│ Core │ memory │ Returns heap usage info & object counts in a
dictionary │\
│ Core │ gc │ Manually trigger Mark-Sweep GC cycle and return freed
bytes│\
│ Core │ length of \$1 │ Return element count of a List, Dict, or String
│\
│ Math │ floor of \$1 │ Return largest integer less than or equal to
number │\
│ Math │ square root of \$1 │ Return square root of non-negative number
│\
│ Math │ power of \$1 to \$1 │ Return base raised to exponent power
(\$1\^\$2) │\
│ Math │ sin \$1 │ Return trigonometric sine of angle in radians │\
│ Math │ cos \$1 │ Return trigonometric cosine of angle in radians │\
│ Math │ random from \$1 to \$1 │ Return pseudo-random uniform float in
range \[min, max\] │\
│ String │ uppercase \$1 │ Convert ASCII characters in string to
uppercase │\
│ String │ lowercase \$1 │ Convert ASCII characters in string to
lowercase │\
│ String │ trim \$1 │ Remove leading and trailing whitespace characters
│\
│ String │ split \$1 by \$1 │ Split string by delimiter into list of
substring tokens │\
│ String │ reverse \$1 │ Return new string with characters reversed
(UTF-8 aware) │\
│ List │ reverse \$1 │ Return new list with elements in reverse order │\
│ List │ join \$1 with \$1 │ Concatenate list of items joined by
delimiter string │\
│ List │ pop from \$1 │ Remove and return last element from list │\
│ List │ shift from \$1 │ Remove and return first element from list
(fast memmove) │\
│ List │ index of \$1 in \$1 │ Return 1-based index of item in list, or
nil if not found │\
│ List │ numbers in \$1 in base \$1 │ Parse string or list of digits in
specified numeric radix │\
│ IO │ read file \$1 │ Read entire file from filesystem as UTF-8 string
│\
│ IO │ write \$1 to \$1 │ Write UTF-8 string to specified filesystem
file path │\
│ IO │ append \$1 to file \$1 │ Append UTF-8 string to specified file
path │\
│ IO │ file \$1 exists │ Return true if file exists at specified path,
else false │\
└────────────┴─────────────────────────────┴────────────────────────────────────────────────────────────┘

[]{#X49522d5e4de2a70065f66930d5db2dc177470f5 .anchor}APPENDIX D:
COMPLETE SOURCE CODE OF ALGORITHMIC CASE STUDIES

D.1 Dijkstra's Single-Source Shortest Path Algorithm (`dijkstra``.moon`)

\##\
Dijkstra\'s Single-Source Shortest Path in MOON\
To demonstrate natural phrasal subroutines also using dictionary
mappings\
\##\
\
let find min node in (dist: Dict) given (visited: Dict):\
let minimum distance be 999999\
let min node be nil\
for each node, d in dist:\
if not visited\[node\] and d \< min dist:\
set minimum distance to d\
set min node to node\
end if\
end for\
give min node\
end\
\
let dijkstra on (graph: Dict) from (start node: String):\
let distance be {}\
let visited be {}\
\
for each node, neighbors in graph:\
set distance\[node\] to 999999\
set visited\[node\] to false\
end for\
set dist\[start node\] to 0\
\
let total nodes be 5\
let step be 1\
while step \<= total nodes:\
let u be find min node in dist given visited\
if u is nil:\
break\
end if\
set visited\[u\] to true\
\
let neighbors be graph\[u\]\
for each v, weight in neighbors:\
if not visited\[v\] and dist\[u\] + weight \< dist\[v\]:\
set dist\[v\] to dist\[u\] + weight\
end\
end for\
update step + 1\
end while\
give dist\
end\
\
\# Execution Demonstration\
let network be {\
\"A\": {\"B\": 4, \"C\": 2},\
\"B\": {\"A\": 4, \"C\": 1, \"D\": 5},\
\"C\": {\"A\": 2, \"B\": 1, \"D\": 8, \"E\": 10},\
\"D\": {\"B\": 5, \"C\": 8, \"E\": 2},\
\"E\": {\"C\": 10, \"D\": 2}\
}\
\
let shortest paths be dijkstra on network from \"A\"\
show \"Shortest distances from Node A:\"\
for each target, distance in shortest paths:\
show \" - To Node \`target\`: Distance = \`distance\`\"\
end

D.2 In-Place QuickSort Algorithm with 1-Based Indexing
(`quicksort``.moon`)

\##\
QuickSort Algorithm in MOON\
Demonstrating 1-based indexing, slicing, and list comprehensions\
\##\
\
let quick sort of (array: List):\
give array if array's length \<= 1\
\
let pivot be items\[1\] \# first item\
let rest be items\[2 to end\] \# second item till the last\
let lesser items be \[ for each x in rest keep x if x \<= pivot \]\
let greater items be \[ for each x in rest keep x if x \> pivot \]\
\
give (quick sort of lesser items) + \[pivot\] + (quick sort of greater
items)\
end\
\
\# Execution Demonstration\
let scores be \[88, 42, 95, 12, 67, 34, 100, 56, 73\]\
show \"Unsorted: \`scores\`\"\
let sorted scores be quick sort scores\
show \"Sorted: \`sorted scores\`\"
