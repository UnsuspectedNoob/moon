let fib (n: Number):
  if n <= 1:
    give n
  end
  let a be fib (n - 1)
  let b be fib (n - 2)
  give a + b
end

show fib 10
show fib 20
