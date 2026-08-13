##
  test_for_spaced_vars.moon
  Tests for each loops and comprehensions using spaced and literal-prefixed iterator variables
##

# 1. Spaced iterator with literal prefix
let collected prices be []
for each false price in [3.63, 4.3, 40, 200.3, 1.29]:
  add false price to collected prices
end
show collected prices[1] == 3.63

# 2. Spaced iterator with spaced index variable
let items be ["a", "b", "c"]
let indices be []
for each current item, item index in items:
  add item index to indices
end
show indices[1] == 1
show indices[3] == 3

# 3. List comprehension with spaced iterator
let doubled be [for each item val in [1, 2, 3] keep item val * 2]
show doubled[1] == 2
show doubled[3] == 6

# 4. Dictionary comprehension with spaced iterator
let lookup be {for each true key in [10, 20] keep true key: true key * 2}
show lookup[10] == 20
show lookup[20] == 40
