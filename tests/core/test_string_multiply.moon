# Basic repetition
let a be "a" * 3
show a
# expect: aaa

# Commutativity
let b be 4 * "b"
show b
# expect: bbbb

# Float truncation
let c be "c" * 2.9
show c
# expect: cc

# Zero count
let d be "x" * 0
show d
# expect: 

# Negative count
let e be "y" * -5
show e
# expect: 

# Rope repetition
let f be "rope" + "str"
let g be f * 2
show g
# expect: ropestrropestr

let h be 2.1 * f
show h
# expect: ropestrropestr
