
# Program to turn numbers to
# their roman numeral equivalent.

let list be [ 10000, 5000, 1000, 500, 100, 50, 10, 5, 1 ]
let roman table be {
  1: "i",
  5: "v",
  10: "x",
  50: "l",
  100: "c",
  500: "d",
  1000: "m",
}

# phrase to split a number into its ROMAN parts
let (n: Number) split into parts:
  let l be [ for i in list keep 0 ]
  for d, i in list:
    skip if n < d

    if n = d:
      update l[i] + 1
      quit
    else: # n > d
      set l[i] to floor of n / d
      update n - l[i] * d
    end if
  end for

  give l
end

let parse (l: List):
  set l to l[1 to end]

  let one be l's length mod 2 is not 0
  let roman be ""

  for a, i in l:
    if one:
      add "`roman table[list.i]`" * a to roman if a < 4

      set one to not one
    else:
      if l[i + 1] < 4:
        add "`roman table[list.i]`" * a to roman
      else:
        if a is 0
          add "`roman table [ list[i + 1] ]``roman table [ list[i] ]`" to roman
      else
        add "`roman table [ list[i + 1] ]``roman table [ list[i - 1] ]`" to roman
      set l[i + 1] to 0
    end

    set one to not one
  end
end

give uppercase roman
end

let roman numeral of (n: Number):
  let l, roman be n split into parts, parse l
  give roman
end

while true:
  show roman numeral of (ask "Number? ") as Number
end
