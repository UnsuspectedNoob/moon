#!/bin/bash

# Build the latest executable
make release

GREEN="\033[92m"
RED="\033[91m"
RESET="\033[0m"

echo "Running CLI tests for -e flag..."

pass_count=0
fail_count=0

# Test 1: Basic inline code
OUTPUT=$(./moon -e 'show 1 + 2')
if [ "$OUTPUT" == "3" ]; then
    echo -e "${GREEN}[PASS]${RESET} Test 1: Basic inline code"
    pass_count=$((pass_count+1))
else
    echo -e "${RED}[FAIL]${RESET} Test 1: Basic inline code (Expected 3, got '$OUTPUT')"
    fail_count=$((fail_count+1))
fi

# Test 2: Multiline code
OUTPUT=$(./moon -e '
let fib (n: Number):
  if n <= 1:
    give n
  end
  let a be fib (n - 1)
  let b be fib (n - 2)
  give a + b
end
show fib 10
')
if [ "$OUTPUT" == "55" ]; then
    echo -e "${GREEN}[PASS]${RESET} Test 2: Multiline inline code"
    pass_count=$((pass_count+1))
else
    echo -e "${RED}[FAIL]${RESET} Test 2: Multiline inline code (Expected 55, got '$OUTPUT')"
    fail_count=$((fail_count+1))
fi

# Test 3: Missing argument error
OUTPUT=$(./moon -e 2>&1)
EXIT_CODE=$?
if [[ "$OUTPUT" == *"Option -e requires an argument."* ]] && [ $EXIT_CODE -eq 64 ]; then
    echo -e "${GREEN}[PASS]${RESET} Test 3: Missing argument error"
    pass_count=$((pass_count+1))
else
    echo -e "${RED}[FAIL]${RESET} Test 3: Missing argument error (Expected 64, got $EXIT_CODE)"
    fail_count=$((fail_count+1))
fi

# Test 4: Conflict with file path
OUTPUT=$(./moon -e 'show 1' dummy.moon 2>&1)
EXIT_CODE=$?
if [[ "$OUTPUT" == *"Cannot provide both a file path and -e"* ]] && [ $EXIT_CODE -eq 64 ]; then
    echo -e "${GREEN}[PASS]${RESET} Test 4: Conflict with file path"
    pass_count=$((pass_count+1))
else
    echo -e "${RED}[FAIL]${RESET} Test 4: Conflict with file path (Expected 64, got $EXIT_CODE)"
    fail_count=$((fail_count+1))
fi

echo "========================================"
echo "CLI Tests passed: $pass_count"
echo "CLI Tests failed: $fail_count"

if [ $fail_count -ne 0 ]; then
    exit 1
fi
exit 0
