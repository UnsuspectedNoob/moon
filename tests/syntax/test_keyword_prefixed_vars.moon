##
  test_keyword_prefixed_vars.moon
  Tests spaced variables and mutations starting with literal keywords (false, true, nil)
##

let false price be 3.63
let true value be 42
let nil flag be 99

show false price == 3.63
show true value == 42
show nil flag == 99

set false price to 10.5
show false price == 10.5

let first var, false item, third var be 1, 2, 3
show first var == 1
show false item == 2
show third var == 3
