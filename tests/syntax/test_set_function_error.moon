##
  test_set_function_error.moon
  Tests that referencing the root word of a phrasal function throws an Undefined variable error.
##

let max of (a, b):
  give a if a > b else b
end

show max
# expect error: Undefined variable 'max'.
