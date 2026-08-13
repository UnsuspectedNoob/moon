show "=========================================="
show "   M.O.O.N. CYBER-OPS TERMINAL v1.0       "
show "=========================================="

# --- 1. BLUEPRINTS & OOP ---
type Node:
  ip,
  encryption,
  is_compromised,
  data
end

type Firewall:
  ip,
  strength,
  is_breached
end

# --- 2. INSTANTIATION & CLONING ---
let gateway be Firewall with
  ip: "10.0.0.254",
  strength: 1024,
  is_breached: false
end

let target_alpha be Node with
  ip: "10.0.0.5",
  encryption: 256,
  is_compromised: false,
  data: [ "passwords.txt", "financials.csv", "auth_keys.rsa" ]
end

# --- 3. MULTIPLE DISPATCH & UNION TYPES ---

# Signature 1: Breaching a Firewall
let breach system (target: Firewall):
  show "Initiating brute force on firewall `target's ip`..."
  let current_strength be target's strength

  while current_strength > 0:
    let drop be 250
    update current_strength - drop
  end

  set target's is_breached to true
  give "Firewall `target's ip` completely bypassed."
end

# Signature 2: Hacking a standard Node
let breach system (target: Node):
  give "Target already compromised!" if target's is_compromised

  show "Decrypting node `target's ip` (`target's encryption`-bit)..."
  set target's is_compromised to true

  let stolen_intel be {
    for each file, index in target's data:
      let size be index * 1024 + 512
      keep file: size unless size > 2000
    end
  }

  give stolen_intel
end

# --- 4. EXECUTION ---
let firewall_log be breach system gateway
show firewall_log

let payload be breach system target_alpha

show "--- MISSION COMPLETE ---"
show "Extracted Data Packages:"

for each file_name, file_size in payload:
  let clean_name be uppercase file_name
  show " [+] `clean_name` (`file_size` bytes)"
end

show "=========================================="
