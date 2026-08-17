##
  test_error_ada_if.moon
  Tests mismatched block terminator error.
##

if true:
  show "hello"
end for

# expect error: You are trying to close a 'if/unless' block, but you typed 'end for'.
