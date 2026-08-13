# Formal Grammar Specification for the MOON Programming Language

This document specifies the official, physical lexical and syntactic grammar of the **MOON Programming Language**. All definitions, keywords, operator precedence levels, and parsing semantics herein are directly extracted and verified against the MOON compiler and virtual machine codebase (`src/scanner.c`, `src/scanner.h`, `src/ast.h`, `src/parser.c`, `src/sigtrie.c`, `src/sigtrie.h`).

---

## 1. Overview & EBNF Notation Legend

MOON utilizes a hybrid grammar model pairing **Top-Down Operator Precedence (Pratt Parsing)** for expressions with a **Signature Prefix Trie Automaton (`SigTrie`)** for extensible, natural-language phrasal functions, spaced identifiers, and infix operators.

### 1.1 Notation Conventions

| Notation | Grammatical Meaning |
|---|---|
| `::=` | Production definition rule |
| `|` | Alternation (choice between mutually exclusive forms) |
| `[ ... ]` | Optional element (0 or 1 occurrence) |
| `{ ... }` | Iteration / Repetition (0 or more occurrences) |
| `( ... )` | Syntactic grouping |
| `"..."` | Exact literal token or keyword string |
| `TOKEN_NAME` | Lexical terminal token recognized by the scanner |
| `/* ... */` | Informative grammar annotation or constraint |

---

## 2. Lexical Grammar & Token Taxonomy

### 2.1 Source Encoding & Character Streams
MOON source text is processed as a stream of UTF-8 characters. Newlines (`\n`, `\r\n`) serve as default statement terminators unless explicitly suppressed by enclosing parentheses `()`, brackets `[]`, or trailing binary operators.

### 2.2 Complete Keyword Manifest (36 Keywords)
The scanner recognizes exactly **36 reserved keywords** categorized by semantic domain:

| Domain | Keywords | Scanner TokenType |
|---|---|---|
| **Declaration & Binding** | `let`, `be`, `set`, `to`, `type` | `TOKEN_LET`, `TOKEN_BE`, `TOKEN_SET`, `TOKEN_TO`, `TOKEN_TYPE` |
| **Mutation & Action** | `update`, `add`, `with` | `TOKEN_UPDATE`, `TOKEN_ADD`, `TOKEN_WITH` |
| **Control Flow & Branching** | `if`, `unless`, `else`, `then`, `end` | `TOKEN_IF`, `TOKEN_UNLESS`, `TOKEN_ELSE`, `TOKEN_THEN`, `TOKEN_END` |
| **Iteration & Loops** | `while`, `until`, `for`, `each`, `from`, `by`, `in` | `TOKEN_WHILE`, `TOKEN_UNTIL`, `TOKEN_FOR`, `TOKEN_EACH`, `TOKEN_FROM`, `TOKEN_BY`, `TOKEN_IN` |
| **Jump & Subroutine Control** | `give`, `break`, `quit`, `skip` | `TOKEN_GIVE`, `TOKEN_BREAK`, `TOKEN_QUIT`, `TOKEN_SKIP` |
| **Relational & Boolean Operators** | `is`, `not`, `and`, `or`, `mod` | `TOKEN_IS`, `TOKEN_NOT`, `TOKEN_AND`, `TOKEN_OR`, `TOKEN_MOD` |
| **Type Cast & Module Import** | `as`, `load` | `TOKEN_AS`, `TOKEN_LOAD` |
| **Comprehensions & Evaluation** | `keep`, `it` | `TOKEN_KEEP`, `TOKEN_IT` |
| **Literal Constants** | `true`, `false`, `nil` | `TOKEN_TRUE`, `TOKEN_FALSE`, `TOKEN_NIL` |

### 2.3 Comments
MOON provides two distinct comment formats:
1. **Single-Line Comments**: Begin with `#` and consume all characters until the terminating newline `\n` or `EOF`.
2. **Indented Multiline Comments**: Begin with `##` at a specific column depth $C$. The scanner consumes subsequent lines until encountering a non-blank line whose indentation column is less than or equal to $C$, automatically backtracking the scanner position.

```
Comment          ::= SingleLineComment | MultiLineComment ;
SingleLineComment::= "#" { ANY_CHAR_EXCEPT_NEWLINE } NEWLINE ;
MultiLineComment ::= "##" { ANY_CHAR_EXCEPT_NEWLINE } NEWLINE { INDENT_LINE } ;
```

### 2.4 Literals
```
Literal          ::= NumberLiteral | BooleanLiteral | NilLiteral | StringLiteral ;
NumberLiteral    ::= DecimalLiteral | HexLiteral | BinaryLiteral ;
DecimalLiteral   ::= DIGIT { DIGIT } [ "." DIGIT { DIGIT } ] ;
HexLiteral       ::= "0" ( "x" | "X" ) HEX_DIGIT { HEX_DIGIT } ;
BinaryLiteral    ::= "0" ( "b" | "B" ) BIN_DIGIT { BIN_DIGIT } ;

BooleanLiteral   ::= "true" | "false" ;
NilLiteral       ::= "nil" ;

StringLiteral    ::= SingleLineString | MultiLineString | InterpolatedString ;
SingleLineString ::= '"' { ESCAPED_CHAR | '""' | ANY_EXCEPT_QUOTE } '"' ;
MultiLineString  ::= "'''" { ANY_CHAR } "'''" ;
```

#### String Interpolation Pipeline
String interpolation embeds dynamic expressions inside strings using backticks:
```
"Hello, `user name`! You have `items count + 1` messages."
```
The scanner splits interpolated strings into a stateful token sequence:
- `TOKEN_STRING_OPEN`: Leading string prefix ending at first backtick (`"Hello, `).
- `TOKEN_STRING_MIDDLE`: String segment between consecutive expressions (`` ! You have ` ``).
- `TOKEN_STRING_CLOSE`: Trailing string segment ending at closing quote (``  messages." ``).

### 2.5 Spaced Identifiers & Phrasal Disambiguation
Identifiers in MOON may span multiple whitespace-separated words (e.g., `student first name`, `player score`). 
- **Scanning Rule**: Individual words are scanned as discrete alphanumeric tokens.
- **Parsing Resolution**: When in identifier context (declarations, parameters, lookahead), the parser stitches words until encountering a delimiter token (`be`, `to`, `is`, `colons`, commas, arithmetic operators, or `\n`).
- **Signature Exclusion**: The parser validates candidates against the `SigTrie` automaton. A sequence cannot resolve to a multi-word variable if it collides with a registered phrasal function.

---

## 3. Operator Precedence & Binding Power Hierarchy

MOON expressions are parsed using Pratt's Top-Down Operator Precedence engine. The precedence levels, numeric binding powers, associativity rules, and associated tokens are specified below:

| Precedence Enum | Level | Associativity | Operators / Grammatical Constructs |
|---|---|---|---|
| `PREC_NONE` | 0 | None | Expression terminators, statements, `end`, `)` |
| `PREC_RANGE` | 1 | Left | `to`, `by` |
| `PREC_OR` | 2 | Left | `or` |
| `PREC_AND` | 3 | Left | `and` |
| `PREC_COMPARISON` | 4 | Left | `is`, `is not`, `is in`, `is between`, `<`, `<=`, `>`, `>=`, `==`, `!=` |
| `PREC_TERM` | 5 | Left | `+`, `-` (Binary addition, subtraction, string concatenation) |
| `PREC_FACTOR` | 6 | Left | `*`, `/`, `%`, `mod` |
| `PREC_CAST` | 7 | Left | `as` (Dynamic type conversion and dictionary hydration) |
| `PREC_UNARY` | 8 | Right | `not`, `!`, `-` (Unary negation), `*` (Explicit sticky reference) |
| `PREC_PHRASE` | 9 | Left | Custom Infix Phrasal Operators (e.g., `a plus b`, `x raised to y`) |
| `PREC_CALL` | 10 | Left | Subscript `[ ]`, Member `.`, Possessive `'s`, Struct `{ }`, `with` |
| `PREC_PRIMARY` | 11 | None | Literals, Variables, Grouped `( )`, List `[ ]`, Dict `{ }` |

---

## 4. Formal EBNF Grammar Specification

### 4.1 Program & Declarations
```ebnf
Program          ::= { Statement } TOKEN_EOF ;

Statement        ::= LetDecl
                   | SetStmt
                   | UpdateStmt
                   | AddStmt
                   | GiveStmt
                   | BreakStmt
                   | SkipStmt
                   | LoadStmt
                   | IfStmt
                   | UnlessStmt
                   | WhileStmt
                   | UntilStmt
                   | ForStmt
                   | TypeDecl
                   | ExpressionStmt ;

Block            ::= { Statement } ;
```

### 4.2 Variable Declarations & Mutations
```ebnf
LetDecl          ::= "let" ( VarBinding | PhrasalFunctionDecl | ExtensionMethodDecl ) ;

VarBinding       ::= SpacedIdentList "be" ExpressionList [ StatementModifier ] ;
SpacedIdentList  ::= SpacedIdentifier { "," SpacedIdentifier } ;
ExpressionList   ::= Expression { "," Expression } ;

SetStmt          ::= "set" LValueList "to" ExpressionList [ StatementModifier ] ;
LValueList       ::= LValue { "," LValue } ;
LValue           ::= SpacedIdentifier
                   | PostfixExpr "[" Expression "]"
                   | PostfixExpr "." IDENTIFIER
                   | PostfixExpr "'s" IDENTIFIER ;

UpdateStmt       ::= "update" LValue "by" Expression [ StatementModifier ] ;
AddStmt          ::= "add" Expression "to" LValue [ StatementModifier ] ;
GiveStmt         ::= "give" [ Expression ] [ StatementModifier ] ;
BreakStmt        ::= ( "break" | "quit" ) [ StatementModifier ] ;
SkipStmt         ::= "skip" [ StatementModifier ] ;
LoadStmt         ::= "load" StringLiteral ;

ExpressionStmt   ::= Expression [ StatementModifier ] ;
```

### 4.3 Control Flow & Loops
```ebnf
IfStmt           ::= "if" Expression ":" NEWLINE Block
                     { "else" "if" Expression ":" NEWLINE Block }
                     [ "else" ":" NEWLINE Block ]
                     "end" ;

UnlessStmt       ::= "unless" Expression ":" NEWLINE Block
                     [ "else" ":" NEWLINE Block ]
                     "end" ;

WhileStmt        ::= "while" Expression ":" NEWLINE Block "end" ;
UntilStmt        ::= "until" Expression ":" NEWLINE Block "end" ;

ForStmt          ::= "for" "each" ( ForInLoop | ForRangeLoop ) ":" NEWLINE Block "end" ;
ForInLoop        ::= SpacedIdentifier [ "," SpacedIdentifier ] "in" Expression ;
ForRangeLoop     ::= SpacedIdentifier "from" Expression "to" Expression [ "by" Expression ] ;

StatementModifier::= ( "if" Expression ) | ( "unless" Expression ) ;
```

### 4.4 Phrasal Functions & Extension Methods
```ebnf
PhrasalFunctionDecl ::= PhrasalSignature ":" NEWLINE Block "end" ;

PhrasalSignature    ::= [ "(" ParameterList ")" ] IDENTIFIER { SignatureSegment } ;
SignatureSegment    ::= IDENTIFIER | "(" ParameterList ")" ;
ParameterList       ::= Parameter { "," Parameter } ;
Parameter           ::= SpacedIdentifier [ ":" TypeAnnotation ] ;

ExtensionMethodDecl ::= "(" SpacedIdentifier ":" TypeAnnotation ")" "'s" ExtensionSignature ":" NEWLINE Block "end" ;
ExtensionSignature  ::= IDENTIFIER { SignatureSegment } ;

TypeAnnotation      ::= PrimaryType { "or" PrimaryType } ;
PrimaryType         ::= IDENTIFIER ;
```

### 4.5 Type Blueprint Declarations
```ebnf
TypeDecl            ::= "type" IDENTIFIER ( TypeAlias | TypeStruct ) ;
TypeAlias           ::= "is" TypeAnnotation ;
TypeStruct          ::= ":" NEWLINE { PropertyDecl } "end" ;
PropertyDecl        ::= SpacedIdentifier "is" Expression NEWLINE ;
```

### 4.6 Expressions & Pratt Precedence Productions
```ebnf
Expression          ::= TernaryExpr ;

TernaryExpr         ::= RangeExpr [ "if" Expression "else" Expression ] ;

RangeExpr           ::= LogicalOrExpr [ "to" LogicalOrExpr [ "by" LogicalOrExpr ] ] ;

LogicalOrExpr       ::= LogicalAndExpr { "or" LogicalAndExpr } ;

LogicalAndExpr      ::= ComparisonExpr { "and" ComparisonExpr } ;

ComparisonExpr      ::= CastExpr { ComparisonOp CastExpr }
                      | CastExpr "is" "between" CastExpr "and" CastExpr
                      | CastExpr "is" "in" CastExpr ;

ComparisonOp        ::= "is" | "is" "not" | "==" | "!=" | "<" | "<=" | ">" | ">=" ;

CastExpr            ::= TermExpr { "as" TypeAnnotation } ;

TermExpr            ::= FactorExpr { ( "+" | "-" ) FactorExpr } ;

FactorExpr          ::= UnaryExpr { ( "*" | "/" | "%" | "mod" ) UnaryExpr } ;

UnaryExpr           ::= ( "not" | "!" | "-" | "*" ) UnaryExpr
                      | PhrasalInfixExpr ;

PhrasalInfixExpr    ::= PostfixExpr [ InfixSignatureCall ] ;

PostfixExpr         ::= PrimaryExpr { Subscript | MemberDot | MemberPossessive | Instantiation } ;
Subscript           ::= "[" Expression [ "to" Expression [ "by" Expression ] ] "]" ;
MemberDot           ::= "." IDENTIFIER ;
MemberPossessive    ::= "'s" IDENTIFIER ;
Instantiation       ::= "{" [ NamedArgumentList ] "}"
                      | "with" "{" NamedArgumentList "}" ;
NamedArgumentList   ::= NamedArgument { "," NamedArgument } ;
NamedArgument       ::= SpacedIdentifier "is" Expression ;

PrimaryExpr         ::= NumberLiteral
                      | BooleanLiteral
                      | NilLiteral
                      | StringLiteral
                      | InterpolatedString
                      | "it"
                      | SpacedIdentifier
                      | PhrasalPrefixCall
                      | GroupedExpr
                      | ListLiteral
                      | DictLiteral
                      | ComprehensionExpr ;

GroupedExpr         ::= "(" Expression ")" ;
ListLiteral         ::= "[" [ ExpressionList ] "]" ;
DictLiteral         ::= "{" [ DictEntryList ] "}" ;
DictEntryList       ::= DictEntry { "," DictEntry } ;
DictEntry           ::= Expression ":" Expression ;

ComprehensionExpr   ::= "[" "for" "each" SpacedIdentifier "in" Expression [ "if" Expression ] "keep" ( Expression | Expression ":" Expression ) "]" ;
```

---

## 5. Phrasal Signatures & SigTrie Mangling Semantics

MOON functions and custom operators do not require rigid parentheses or comma barriers. Signatures are parsed into deterministic DFA lookup paths via `SigTrie`.

### 5.1 Mangling Transformation Rules
A phrasal signature interleaves literal word labels and argument segments `($N)`:
1. **Argument Arity**: An argument segment of $N$ comma-separated parameters is encoded as `$N`.
2. **Word Separation**: Consecutive literal label tokens are joined with `#`.
3. **Leading Arguments**: If an argument precedes the root word, it creates an **Infix Phrase** registered as `rootWord$N`.

### 5.2 Canonical Mangling Examples

| Source Signature Syntax | Mangled Trie Identifier | Call Syntax Example |
|---|---|---|
| `calculate (p: Number) interest at (r: Number) over (y: Number)` | `calculate$1interest#at$1over$1` | `calculate 1000 interest at 0.05 over 3` |
| `(n: Number) factorial` | `factorial$1` | `5 factorial` |
| `(a: Number) plus (b: Number)` | `plus$1` (Infix) | `10 plus 20` |
| `(p: Player)'s heal by (amt: Number)` | `heal#by$1` (Extension) | `hero's heal by 50` |
| `(p: Point) distance to (q: Point)` | `distance#to$1` (Infix) | `p1 distance to p2` |

### 5.3 Expression Boundary Guards (`canStartExpression`)
To prevent infinite lookahead and catastrophic backtracking, the parser utilizes `canStartExpression(TokenType)`. Lookahead halts traversal when encountering non-expression tokens (`\n`, `EOF`, `end`, `else`, `be`, `to`, `comma`, `colon`, binary operators), allowing signature ambiguity resolution in guaranteed $O(K)$ time where $K$ is the word depth of the signature.

---

## 6. Special Syntactic Features

### 6.1 1-Based Bipolar Indexing & Step Slicing
MOON collections use 1-based indexing for intuitive natural-language alignment, alongside negative bipolar indexing:

$$\text{Index Translation}(i, N) = \begin{cases} i - 1 & \text{if } 1 \le i \le N \\ N + i & \text{if } -N \le i \le -1 \\ \text{Error: Index Out of Bounds} & \text{otherwise} \end{cases}$$

Slicing syntax: `collection[start to end by step]`
- `letters[1 to 3]` extracts the first three elements.
- `letters[-3 to -1]` extracts the final three elements.
- `letters[1 to end by 2]` strides across alternate elements.

### 6.2 Sticky Comparison Pronoun (`it`)
The `it` keyword references the cached evaluation of the target in statement modifiers and comparison chains without re-evaluating the left-hand expression.
```moon
let score be 95
set score to 100 if it < 100
```
- During compilation, `score` is evaluated once and stored via `OP_PUSH_STICKY`.
- Subsequent `it` comparisons load the subject via `OP_LOAD_STICKY`.
- Exiting the expression chain emits `OP_POP_STICKY` to clean up `vm.stickyStack`.

### 6.3 Universal Type Casting & Blueprint Hydration (`as`)
The `as` keyword executes strict runtime type conversion and dictionary-to-blueprint hydration:
```moon
type Player:
    name is "",
    health is 0
end

let player data be {"name": "Hero", "health": 100}
let hero be player data as Player
```
- **Primitive Coercion**: `x as String`, `y as Number`, `z as Boolean`.
- **Blueprint Hydration**: Validates all required fields defined in `type Player:` exist in the dictionary, checks type annotations, instantiates the `ObjInstance` on the heap, and populates fields.
