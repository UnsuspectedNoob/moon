let msg be "Hello\nWorld\t!\nQuote: \"Moon\"\nSlash: \\"
show msg

let count be 10
set count to 0 unless count > 5
show count

let list be [1, 2, 3, 4, 5]
let result be [for each x in list keep x if x >= 3]
show result
show "Result length: `result's length`"

# expect: Hello
# expect: World	!
# expect: Quote: "Moon"
# expect: Slash: \
# expect: 10
# expect: [3, 4, 5]
# expect: Result length: 3
