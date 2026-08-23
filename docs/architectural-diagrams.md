# MOON-v3 Architectural Diagrams

These diagrams map directly to the figures referenced in your final year project document. They are written in Mermaid.js, rendering perfectly natively in markdown, and can be easily exported as SVGs for insertion into your `.docx` file using tools like the [Mermaid Live Editor](https://mermaid.live).

## Figure 2.1 & 3.3: SigTrie Deterministic Automaton for Phrasal Signatures
```mermaid
stateDiagram-v2
    direction TB
    [*] --> NODE_LABEL_calculate: "calculate"
    NODE_LABEL_calculate --> NODE_ARG_x: "(x: Number)"
    NODE_ARG_x --> NODE_LABEL_plus: "plus"
    NODE_LABEL_plus --> NODE_ARG_y: "(y: Number)"
    NODE_ARG_y --> NODE_LABEL_times: "times"
    NODE_LABEL_times --> NODE_ARG_z: "(z: Number)"
    NODE_ARG_z --> TERMINAL_PHRASE: [calculate$1_plus$1_times$1]
    
    NODE_LABEL_calculate --> TERMINAL_VARIABLE: [calculate] (Variable Coexistence fallback)
```

## Figure 2.3: Tri-Color Garbage Collection Invariants
```mermaid
flowchart TD
    subgraph White Set [White Set (Unreachable Candidates)]
        W1[Object A]
        W2[Object B]
    end

    subgraph Gray Stack [Gray Stack (vm.grayStack)]
        G1[Object C (In Progress)]
    end

    subgraph Black Set [Black Set (Fully Traced)]
        B1[Object D (Safe)]
    end

    Roots([VM Roots / CallFrames]) --> B1
    B1 -->|Marked & Scanned| G1
    G1 -.->|Pending Tracing| W1
    G1 -.->|Pending Tracing| W2

    classDef white fill:#ffffff,stroke:#333333,stroke-width:2px,color:#000000;
    classDef gray fill:#cccccc,stroke:#333333,stroke-width:2px,color:#000000;
    classDef black fill:#333333,stroke:#333333,stroke-width:2px,color:#ffffff;
    
    class W1,W2 white;
    class G1 gray;
    class B1 black;
```

## Figure 3.1: Complete 6-Stage Compiler and Virtual Machine Execution Pipeline
```mermaid
flowchart LR
    A([Source Memory Buffer]) -->|Zero-Allocation Scanner| B(Token Slices)
    B -->|Pratt Parser & SigTrie DFA| C(Abstract Syntax Tree)
    C -->|Semantic Pass| D(Scope & Local Resolution)
    D -->|Code Generator| E(Bytecode Chunks & Inline Caches)
    E -->|Computed Goto Dispatch| F([Direct-Threaded VM])
```

## Figure 3.2: Lexical Scanner Finite State Machine (FSM) Transition Diagram
```mermaid
stateDiagram-v2
    direction LR
    [*] --> SCAN_START
    SCAN_START --> IDENTIFIER : [a-zA-Z]
    SCAN_START --> NUMBER : [0-9]
    SCAN_START --> STRING_OPEN : "
    
    STRING_OPEN --> CODE_MODE : ` (Interpolation Start)
    CODE_MODE --> STRING_MIDDLE : ` (Interpolation End)
    STRING_MIDDLE --> STRING_CLOSE : "
    
    IDENTIFIER --> KEYWORD_TRIE : Match (add, let, be...)
    IDENTIFIER --> TOKEN_IDENTIFIER : Fallback
    
    KEYWORD_TRIE --> TOKEN_KEYWORD
```

## Figure 3.5: Instruction Dispatch Comparison: Switch-Case vs Direct-Threaded Computed GOTO
```mermaid
graph TD
    subgraph Traditional Switch-Case Dispatch
        direction TB
        Loop((while true)) --> Fetch[Fetch OP_CODE]
        Fetch --> Switch{switch (OP_CODE)}
        Switch -->|case OP_ADD| DoAdd[Execute OP_ADD]
        Switch -->|case OP_SUBTRACT| DoSub[Execute OP_SUBTRACT]
        Switch -->|case OP_MULTIPLY| DoMul[Execute OP_MULTIPLY]
        DoAdd --> Loop
        DoSub --> Loop
        DoMul --> Loop
    end

    subgraph MOON Direct-Threaded Computed GOTO
        direction TB
        Init[goto *dispatchTable] --> ExecAdd[Execute OP_ADD]
        ExecAdd -->|goto *dispatchTable[*ip++]| ExecSub[Execute OP_SUBTRACT]
        ExecSub -->|goto *dispatchTable[*ip++]| ExecMul[Execute OP_MULTIPLY]
        ExecMul -->|goto *dispatchTable[*ip++]| Next[...]
    end
```

## Figure 3.6: Iterative Gray Stack Mark-and-Sweep Worklist Traversal
```mermaid
flowchart TD
    Start([Start GC]) --> MarkRoots[Mark GC Roots<br/>Stack, Globals, Native Types]
    MarkRoots --> PushGray[Push Roots to vm.grayStack]
    
    PushGray --> LoopCondition{vm.grayCount > 0?}
    
    LoopCondition -->|Yes| Pop[Pop Obj from grayStack]
    Pop --> Blacken[Blacken Object]
    Blacken --> Trace[Trace References<br/>Push unmarked children to grayStack]
    Trace --> LoopCondition
    
    LoopCondition -->|No| SweepRoots[Traverse vm.objects linked list]
    SweepRoots --> SweepCondition{obj.isMarked?}
    SweepCondition -->|Yes| Unmark[obj.isMarked = false]
    SweepCondition -->|No| Free[Free Object Memory]
    Unmark --> NextObj[Next Object]
    Free --> NextObj
    NextObj --> SweepLoop{End of list?}
    SweepLoop -->|No| SweepCondition
    SweepLoop -->|Yes| End([End GC])
```

## Figure 3.7: Language Server Protocol (LSP) JSON-RPC Request-Response Lifecycle
```mermaid
sequenceDiagram
    participant Client as IDE Client (VSCode/Neovim)
    participant Server as MOON LSP Server
    
    Client->>Server: initialize (JSON-RPC)
    Server-->>Client: Server Capabilities
    
    Client->>Server: textDocument/didOpen
    Server-->>Client: textDocument/publishDiagnostics
    
    Client->>Server: textDocument/hover (position)
    Server->>Server: extractDocstring()
    Server-->>Client: Hover Result (Markdown)
    
    Client->>Server: textDocument/completion
    Server->>Server: Signature Trie Lookup
    Server-->>Client: Completion Items
```

## Figure 3.8: WebAssembly Browser IDE Pipeline Architecture
```mermaid
graph LR
    subgraph MOON C Engine Codebase
        C[Core VM & Compiler .c files]
    end
    
    subgraph Emscripten Toolchain
        C -->|emcc -O3 -s ASYNCIFY| W_WASM(moon.wasm)
        C -->|emcc -O3 -s EXPORT_ES6| W_JS(moon.js Module)
    end
    
    subgraph Browser Web IDE
        W_WASM -->|WebAssembly Memory| React[React Frontend<br/>Monaco Editor]
        W_JS -->|Asyncify Interop<br/>askNative() suspend| React
    end
```

## Bonus Diagram: C-Struct UML Class Diagram
```mermaid
classDiagram
    class VM {
        +CallFrame[] frames
        +Value[] stack
        +Table globals
        +Obj* objects
        +Obj** grayStack
        +collectGarbage()
    }
    
    class CallFrame {
        +ObjFunction* function
        +uint8_t* ip
        +Value* slots
    }
    
    class Value {
        <<NaN-Boxed uint64_t>>
        +isNumber()
        +isObj()
        +isBool()
        +isNil()
    }
    
    class Obj {
        +ObjType type
        +bool isMarked
    }
    
    VM "1" *-- "many" CallFrame
    VM "1" *-- "many" Value
    VM "1" *-- "many" Obj
    CallFrame "1" o-- "many" Value
```
