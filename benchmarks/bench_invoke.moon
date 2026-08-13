type Player:
  name,
  status:
    give my name
  end
end

let p be Player with name: "Emrys"
end

let i be 0
let start be clock
while i < 1000000:
  p's status
  update i + 1
end
show clock - start
