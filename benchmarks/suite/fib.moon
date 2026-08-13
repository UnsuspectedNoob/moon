let fib (n: Number):
  if n <= 1:
    give n
  end
  let a be fib (n - 1)
  let b be fib (n - 2)
  give a + b
end

let res be fib 32
show res
