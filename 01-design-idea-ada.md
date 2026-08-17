
# Ada-Style Block Terminators (`end if`, `end for`)

Based on our brainstorming, we will implement **optional** Ada-style block terminators in Moon to enhance readability without sacrificing conciseness or breaking existing code.

## 1. The Design: Permissive Mode
Users can optionally append a specific keyword after `end` to clarify which block is closing. 

- **If they just type `end`**: The parser accepts it normally. (Fully backwards compatible).
- **If they type `end [keyword]`**: The parser checks if `[keyword]` matches the block that is currently closing.
    - If it matches (e.g., `end if` closing an `if` block), it consumes it and succeeds.
    - If it mismatches (e.g., `end for` closing an `if` block), the parser throws a helpful syntax error: *"You tried to close an 'if' block with 'end for'."*

This gives developers the freedom to self-document long, nested blocks while keeping short blocks clean.

## 2. Block-Specific Rules

### Control Flow
- **If / Unless Statements**: Can be closed with `end if` or `end unless`. 
  - For `if-else` chains, the entire chain is considered a single `if` statement, so `end if` at the very end of the chain covers the whole structure.
- **For Loops / Comprehensions**: Can be closed with `end for`.
- **While / Until Loops**: Can be closed with `end while` or `end until`.
- **Type Definitions**: Can be closed with `end type`.

### Functions and Declarations
As noted, functions in Moon are declared purely via signatures (e.g., `my func [arg]: ... end`) and don't use an opening keyword like `function`.
- **Functions & Methods**: Will continue to be closed simply with `end`. We will not enforce or expect a suffix for function declarations.

## 3. Implementation Steps

1. **Modify `consumeBlockEnd` in `src/parser.c`:**
   Update the function signature to `static void consumeBlockEnd(Token opener, const char *blockName, TokenType expectedSuffix)`.
   ```c
   static void consumeBlockEnd(Token opener, const char *blockName, TokenType expectedSuffix) {
     if (check(TOKEN_END)) {
       advance(); // Consume 'end'
       
       // If the user provided an extra word after 'end'...
       if (expectedSuffix != TOKEN_NONE && check(expectedSuffix)) {
           advance(); // Consume it (e.g., 'if', 'for')
       } else if (expectedSuffix != TOKEN_NONE) {
           // We might need to check if they typed a WRONG keyword. 
           // If the current token is a keyword like 'for' or 'while', and it DOESN'T match expectedSuffix, throw an error!
       }
       return;
     }
     // ... fallback error logic ...
   }
   ```

2. **Update all callers of `consumeBlockEnd`:**
   - In `parseIf`: `consumeBlockEnd(..., TOKEN_IF)`
   - In `parseWhile`: `consumeBlockEnd(..., TOKEN_WHILE)`
   - In `parseFor`: `consumeBlockEnd(..., TOKEN_FOR)`
   - In `parseType`: `consumeBlockEnd(..., TOKEN_TYPE)`
   - In `parseFunction`: `consumeBlockEnd(..., TOKEN_NONE)` (Just `end` is enough).

3. **Handle Errors Gracefully:**
   If the parser encounters `end for` at the end of an `if` block, it needs to explicitly tell the user that the suffix doesn't match the block being closed.

## User Review Required
Please review the updated plan. Since it's completely backward compatible, existing code won't break, and you'll get immediate readability benefits for long blocks! If you approve, I will begin implementing it.
