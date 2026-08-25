let (n: Number) factorial:
  give 1 if n is 0 or is 1
  give (n-1) factorial * n
end

let factorial (n: Number):
  give 1 if n is 0 or is 1
  give factorial(n-1) * n
end

show 5 factorial
# expect: 120
show factorial(6)
# expect: 720
