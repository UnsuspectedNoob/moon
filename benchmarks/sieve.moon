let primes up to (n: Number):
  let prime be [ for i in 1 to n keep true ]
  set prime[1] to false

  let p be 2

  until p * p > n:
    if prime[p]:
      for i in p * p to n by p:
        set prime[i] to false
      end
    end
    update p + 1
  end

  let count be 0
  for i from 1 to n:
    if prime[i] is true:
      update count + 1
    end
  end

  give count
end

let t0 be clock
let count be primes up to 100000
let elapsed be clock - t0

show "Primes count up to 100,000:"
show count
show "Elapsed time (s):"
show elapsed
