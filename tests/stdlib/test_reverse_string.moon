# tests/stdlib/test_reverse_string.moon
show reverse ""
# expect: 

show reverse "moon"
# expect: noom

# UTF-8 Emoji Support
show reverse "moon 🌟"
# expect: 🌟 noom
