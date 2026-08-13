let eval A (i: Number, j: Number):
  let ij be i + j
  give 1.0 / (ij * (ij + 1) / 2 + i + 1)
end

let eval A times u (n: Number, u: List, au: List):
  for i from 1 to n:
    let sum be 0.0
    for j from 1 to n:
      let a be eval A (i - 1, j - 1)
      update sum + a * u[j]
    end
    set au[i] to sum
  end
end

let n be 300
let u be [ for i in 1 to n keep 1.0 ]
let v be [ for i in 1 to n keep 0.0 ]

eval A times u (n, u, v)

let total be 0.0
for i from 1 to n:
  update total + v[i]
end
show total
