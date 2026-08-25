##
  test_unions.moon
  Tests union types in phrasal signatures
##

let process (x: List or String):
  give x
end

let test2 (x: Number or Any):
  give x
end

show process "hello"
# expect: hello

show process [1, 2, 3]
# expect: [1, 2, 3]

show test2 42
# expect: 42
