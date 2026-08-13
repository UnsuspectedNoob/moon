##
  test_spaced_params.moon
  Tests function and method signatures with multi-word spaced parameter names
##

let compute (total tax, base amount):
  give total tax + base amount
end

show compute(5, 20) == 25

type Calculator:
  result is 0,
  calculate (first num: Number, second num: Number):
    give first num + second num
  end
end

let c be Calculator{}
show c's calculate (10, 25) == 35
