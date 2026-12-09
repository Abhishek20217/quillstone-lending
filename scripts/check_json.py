import json, sys

with open(sys.argv[1]) as fh:
    d = json.load(fh)

states = d["States"]
assert d["StartAt"] in states, "StartAt does not point at a state"
for name, s in states.items():
    nxt = s.get("Next")
    if nxt:
        assert nxt in states, f"{name}: Next '{nxt}' does not exist"
    for c in s.get("Catch", []):
        assert c["Next"] in states, f"{name}: Catch Next '{c['Next']}' does not exist"
    assert s.get("Next") or s.get("End") or s["Type"] in ("Fail", "Succeed"), f"{name}: no Next or End"
print("state machine definition ok")
