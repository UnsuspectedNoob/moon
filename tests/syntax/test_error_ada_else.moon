##
  test_error_ada_else.moon
  Tests mismatched block terminator on an else branch.
##

if true:
  show "hello"
else:
  show "world"
end type

# expect error: You are trying to close a 'alternate' block, but you typed 'end type'.
