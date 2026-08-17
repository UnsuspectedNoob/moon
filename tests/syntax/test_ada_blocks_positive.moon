##
  test_ada_blocks_positive.moon
  Tests optional Ada-style block terminators correctly passing parsing
##

# 1. If / Unless
let x be 10

if x > 5:
  show "big"
end if

unless x < 5:
  show "not small"
end unless

if x == 10:
  show "ten"
else if x > 10:
  show "bigger"
else:
  show "other"
end if

# 2. Loops
for i from 1 to 3:
  show i
end for

while x > 10:
  update x - 1
end while

until x == 10:
  update x + 1
end until

# 3. Type Declarations
type TestType:
  val is 10
end type

# 4. Functions (should be able to just use 'end' without issue, tested implicitly by just executing)
let my func:
  show "hello"
end

# 5. Comprehensions (No terminators, just end)
let l be [for each i in 1 to 5 keep i]
