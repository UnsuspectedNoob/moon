type User Account:
  health is 100,
  name is "Guest"
end

let acc be User Account {
  health: 120,
  name: "Emrys"
}

let get_health (player: User Account):
  give player's health
end

let hp be get_health(acc)
show hp

type Alias Account is User Account
let my acc be Alias Account {
  health: 50
}
show my acc's health

let test cast be my acc as User Account
show test cast's name
