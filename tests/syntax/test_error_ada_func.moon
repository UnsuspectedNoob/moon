##
  test_error_ada_func.moon
  Tests mismatched block terminator on a function block.
##

let my func:
  show "hello"
end if

# expect error: You are trying to close a 'function' block, but you typed 'end if'.
