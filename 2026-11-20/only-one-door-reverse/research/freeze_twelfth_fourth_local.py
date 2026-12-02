"""Freeze a verified current version, keeping exactness gaps explicit."""
import hashlib
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
replica = research.parents[1] / "only-one-door-replica"
tests = replica / "tests/poki-twelfth-fourth"
evidence = tests / "evidence"
r1 = json.loads((evidence / "browser-twelfth-fourth-round1.json").read_text())
r2 = json.loads((evidence / "browser-twelfth-fourth-round2.json").read_text())
by_variant = {r["variant"]: r for r in r1["results"]}
assert by_variant["main"]["end"] == "won"
assert by_variant["high-return"]["stages"][-1]["cause"] == "projectile"
decoy = by_variant["decoy"]["stages"][-1]["frames"][-1]
assert decoy["physics"]["runSpeed"] == 45
assert decoy["physics"]["maxRise"] == 56.25
continuous = next(r for r in r2["results"] if r["variant"] == "continuous")
assert continuous["successor"] == "2-12-5" and len(continuous["stages"]) == 4
assert all(s["end"] == "won" for s in continuous["stages"])
assert next(r for r in r2["results"] if r["variant"] == "main")["end"] == "won"
geometry = json.loads((evidence / "geometry-twelfth-fourth.json").read_text())
assert geometry["different_pixels"] == 0
assert "passed 222 / 222" in (tests / "regression-play.log").read_text()
assert "passed: true" in (tests / "native.log").read_text()
snapshot = tests / "snapshot"
snapshot.mkdir(exist_ok=True)
for name in ("core", "levels", "part-two-jetpacks", "projectiles", "render", "app"):
    path = replica / f"outputs/js/{name}.js"
    if path.exists():
        shutil.copy2(path, snapshot / path.name)
for name in ("route-input", "route-condition"):
    shutil.copy2(replica / f"tests/{name}.js", snapshot / f"{name}.js")
hashes = {str(p.relative_to(tests)): hashlib.sha256(p.read_bytes()).hexdigest()
          for p in sorted(tests.rglob("*")) if p.is_file() and p.name != "SHA256.json"}
(tests / "SHA256.json").write_text(json.dumps(hashes, indent=2)+"\n")
record = {
    "reconstruction_revision": "twelfth-fourth-20261126-r1",
    "source_passed": [f"2-12-{n}" for n in range(1, 5)],
    "replica_passed": [f"2-12-{n}" for n in range(1, 5)],
    "ready_for_1_to_1": False,
    "source_recording": "poki-live/twelfth-fourth/poki2-twelfth4-native-return-dive-r13.json",
    "source_successor": "poki-live/twelfth-fifth/initial-native.png",
    "observed_mechanics": [
        "Top first, right second, optional slowdown decoy, underside fourth, right fifth.",
        "Decoy remains raised while the necessary sequence reveals the door.",
        "Left homing projectile intercepts a fixed high return; timed dive permits escape.",
        "Hidden left exit slides right to x30/y180."
    ],
    "first_round": {"browser": "poki-twelfth-fourth/evidence/browser-twelfth-fourth-round1.json",
                    "main": "won", "high_return": "projectile", "decoy": "slower x and thrust"},
    "comparison": {"source": "Native R13 bypass plus return dive passes; R12 high return fails.",
                   "local": "Same required button sequence and dive passes; high return dies.",
                   "initial_solid_mask_different_pixels": 0, "mask_pixels": geometry["compared_pixels"]},
    "second_round": {"browser": "poki-twelfth-fourth/evidence/browser-twelfth-fourth-round2.json",
                     "continuous_successor": "2-12-5", "continuous_stages": 4,
                     "native": "poki-twelfth-fourth/evidence/native-twelfth-fourth.json",
                     "native_trusted_keys_thrust_release_R": True, "full_routes": "222/222"},
    "pending": ["Continue source fifth and all remaining mainline",
                "Exact button delays, slowdown, homing speed/turn/collision and door motion",
                "Actor/smoke/HUD/map, phone and prior source/exactness gaps"]
}
(research / "poki-part-two-twelfth-fourth-reconstruction.json").write_text(json.dumps(record, indent=2)+"\n")
checkpoint_path = research / "poki-part-two-twelfth-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
checkpoint.update(active="2-12-5", phase="fifth-source-play-pending", local_page="p2",
                  replica_passed=record["replica_passed"],
                  reconstruction_revision=record["reconstruction_revision"],
                  latest_local_evidence="poki-part-two-twelfth-fourth-reconstruction.json",
                  next="Normally play source fifth, reconstruct and verify; continue all mainline.")
checkpoint_path.write_text(json.dumps(checkpoint, indent=2)+"\n")
source_path = research / "poki-part-two-twelfth-fourth-source.json"
source_record = json.loads(source_path.read_text())
source_record["replica_reconstructed"] = True
source_record["local_evidence"] = "poki-part-two-twelfth-fourth-reconstruction.json"
source_record["pending"] = "Exact delays/slowdown/homing/collision/door timing; actor/HUD/map/phone."
source_path.write_text(json.dumps(source_record, indent=2)+"\n")
print({"frozen_files": len(hashes), "continuous_successor": continuous["successor"],
       "ready_for_1_to_1": False})
