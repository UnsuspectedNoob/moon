# 09_mixed_comprehensions.moon
# Tests the new mixed comprehension functionality and loop filters

let list_a be [1, 2, 3]

# Test 1: Mixed comprehensions (inline loops and standard expressions)
let mixed_list be [for i in list_a keep i * 2, 100, 200, for x in 1 to 3 keep x * 10]
show "Mixed List: " + mixed_list

# Test 2: Unparenthesized ternary with if filter
let i be true
let mixed_filtered be [for i in (list_a if i else [0]) if i mod 2 is 1 keep i]
show "Filtered List (should keep odd): " + mixed_filtered

# Test 3: Normal for loops with filter bug fix
let acc be []
for i in list_a if i mod 2 is 0:
    show "Inside loop: " + i
    # should only keep even numbers
    set acc to acc + [i]
end
show "Filtered For Loop (should keep even): " + acc

# Test 4: Mixed Dictionary comprehensions
let mixed_dict be {for x in 1 to 3 keep x: x * 10, "fixed": 999}
show "Mixed Dict: " + mixed_dict

# Test 5: Nested or complex comprehensions
let comp_of_comp be [for x in 1 to 2 keep [for y in 1 to 2 keep x * y]]
show "Nested List: " + comp_of_comp
