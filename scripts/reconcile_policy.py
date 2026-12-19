import hashlib
import json
import pathlib
import sys

policy_path = pathlib.Path("policies/win11-screen-lock.json")
state_path = pathlib.Path(".governance/last-applied-state.json")

policy = json.loads(policy_path.read_text(encoding="utf-8"))
desired_hash = hashlib.sha256(
    json.dumps(policy, sort_keys=True).encode("utf-8")
).hexdigest()

previous_hash = None
if state_path.exists():
    previous_hash = json.loads(state_path.read_text(encoding="utf-8")).get("sha256")

if desired_hash == previous_hash:
    print(f"NO-OP (idempotent): policy matches desired state ({desired_hash[:12]}).")
    sys.exit(0)

print(f"DRIFT/CHANGE DETECTED: {previous_hash} -> {desired_hash[:12]}. Reconcile required.")
