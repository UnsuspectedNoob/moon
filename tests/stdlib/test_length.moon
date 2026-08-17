# tests/stdlib/test_length.moon
let emptyStr be ""
let word be "moon"
let emoji be "🌟"

show length of emptyStr
# expect: 0
show length of word
# expect: 4
show length of emoji
# expect: 1

let emptyList be []
let list be [1, 2, 3]

show length of emptyList
# expect: 0
show length of list
# expect: 3

let emptyDict be {}
let dict be { "a": 1, "b": 2 }

show length of emptyDict
# expect: 0
show length of dict
# expect: 2
