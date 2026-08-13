
let x be 30
let change global:
  update x * 30
  give x
end

let z be change global
let a, b, c be z
show "a: `a`, b: `b`, c: `c`"
