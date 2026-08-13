# ---------------------------------------------------------
# FIZZBUZZ ALGORITHM
# Showcases Moon's pattern-matching / conditionals and loops
# ---------------------------------------------------------
for i from 1 to 100:
  if i mod 15 is 0:
    show "FizzBuzz"
  else if i mod 3 is 0:
    show "Fizz"
  else if i mod 5 is 0:
    show "Buzz"
  else:
    show i
  end
end
