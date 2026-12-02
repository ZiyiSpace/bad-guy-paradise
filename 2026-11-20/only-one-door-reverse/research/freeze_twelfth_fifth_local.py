"""Freeze current browser passage, independent mask check and regressions."""
import hashlib
import json
import shutil
from pathlib import Path

research = Path(__file__).resolve().parent
replica = research.parents[1] / "only-one-door-replica"
tests = replica / "tests/poki-twelfth-fifth"
evidence = tests / "evidence"
r1 = json.loads((evidence / "browser-twelfth-fifth-round1.json").read_text())
r2 = json.loads((evidence / "browser-twelfth-fifth-round2.json").read_text())
variants = {r["variant"]: r for r in r1["results"]}
assert variants["main"]["end"] == "won"
assert variants["direct-corridor"]["stages"][-1]["cause"] == "projectile"
assert variants["wrong-maze"]["stages"][-1]["cause"] == "saw"
continuous = r2["results"][0]
assert continuous["successor"] == "2-13-1" and len(continuous["stages"]) == 5
assert all(s["end"] == "won" for s in continuous["stages"])
last = continuous["stages"][-1]
assert max(f["cameraOffsetY"] for f in last["frames"]) > 1500
assert any(f["projectiles"] and f["player"]["y"] < -600 for f in last["frames"])
assert any(f["events"][3] for f in last["frames"])
geometry = json.loads((evidence / "geometry-twelfth-fifth.json").read_text())
assert geometry["different_pixels"] == 0
native = json.loads((evidence / "native-twelfth-fifth.json").read_text())
assert native["reset"]["cameraOffsetY"] == 0 and not any(native["reset"]["events"])
for source, name in (
    ("/tmp/twelfth-fifth-current-regression-play.log", "regression-play.log"),
    ("/tmp/twelfth-fifth-current-fidelity.log", "fidelity.log"),
    ("/tmp/twelfth-fifth-projectile-negatives.log", "projectile-negatives.log"),
    ("/tmp/twelfth-fifth-native.log", "native.log"),
    ("/tmp/twelfth-fifth-browser-round1.log", "browser-round1.log"),
    ("/tmp/twelfth-fifth-browser-round2.log", "browser-round2.log"),
):
    shutil.copy2(source, tests / name)
assert "passed 222 / 222" in (tests / "regression-play.log").read_text()
assert "passed: true" in (tests / "native.log").read_text()
snapshot = tests / "snapshot"
snapshot.mkdir(exist_ok=True)
for path in (replica / "outputs/js").glob("*.js"):
    shutil.copy2(path, snapshot / path.name)
for name in ("route-input", "route-condition"):
    shutil.copy2(replica / f"tests/{name}.js", snapshot / f"{name}.js")
hashes = {str(p.relative_to(tests)): hashlib.sha256(p.read_bytes()).hexdigest()
          for p in tests.rglob("*") if p.is_file() and p.name != "SHA256.json"}
(tests / "SHA256.json").write_text(json.dumps(hashes, indent=2)+"\n")
record = {
    "reconstruction_revision": "twelfth-fifth-20261126-r1",
    "source_passed": [f"2-12-{i}" for i in range(1, 6)],
    "replica_passed": [f"2-12-{i}" for i in range(1, 6)],
    "ready_for_1_to_1": False,
    "source_recording": "poki-live/twelfth-fifth/poki2-twelfth5-native-maze-switch-r26.json",
    "source_postcondition": "poki-live/twelfth-fifth/fifth-success-map-native.png",
    "first_round": {"browser": "poki-twelfth-fifth/evidence/browser-twelfth-fifth-round1.json",
                    "main": "won", "direct_corridor": "projectile", "wrong_maze": "saw"},
    "comparison": {"method": "Original visible sequence versus current browser routes, native control and independent PNG masks.",
                   "revision": "Initial middle teeth appear only after gap crossing; correct HUD boundary63 excludes UI from terrain mask.",
                   "initial_solid_different_pixels": 0, "compared_pixels": geometry["compared_pixels"],
                   "limit": geometry["limit"]},
    "second_round": {"browser": "poki-twelfth-fifth/evidence/browser-twelfth-fifth-round2.json",
                     "continuous_stages": 5, "continuous_successor": "2-13-1",
                     "native": "poki-twelfth-fifth/evidence/native-twelfth-fifth.json",
                     "current_routes": "222/222", "camera_reset": 0},
    "pending": ["All remaining original mainline including third map",
                "Exact thrust/braking, triggers, saw growth/speed, projectile timings/collisions and camera",
                "Dynamic/complete pixels, actor/smoke/HUD/map, phone and prior source-recording gaps"]
}
(research / "poki-part-two-twelfth-fifth-reconstruction.json").write_text(json.dumps(record, indent=2)+"\n")
checkpoint_path = research / "poki-part-two-twelfth-checkpoint.json"
checkpoint = json.loads(checkpoint_path.read_text())
source_path = research / "poki-part-two-twelfth-fifth-source.json"
source = json.loads(source_path.read_text())
source.update(replica_reconstructed=True, local_evidence="poki-part-two-twelfth-fifth-reconstruction.json",
              pending="Exact motions/timings/collisions, HUD/map/actor and phone; remaining mainline.")
source_path.write_text(json.dumps(source, indent=2)+"\n")
checkpoint.update(phase="five-rooms-passed-next-mainline-pending",
                  replica_passed=record["replica_passed"],
                  reconstruction_revision=record["reconstruction_revision"],
                  latest_local_evidence="poki-part-two-twelfth-fifth-reconstruction.json",
                  geometry=source["geometry"],
                  next="Normal Space on selected next mainline map door; play and reconstruct all remaining mainline.")
checkpoint_path.write_text(json.dumps(checkpoint, indent=2)+"\n")
baseline = research.parent / "outputs/poki-baseline.md"
text = baseline.read_text()
marker = "第十二组第五关：竖向喷气背包"
if marker not in text:
    baseline.write_text(text + "\n\n" + marker + "\n\n"
        "原作R26以一次原生按键记录越过两排锯、按两块浮动按钮，诱发上层炮台后退回右侧开口等弹通过，再诱发迷宫第二挡板向右换边，从左侧飞到390/-1440出口；独立原生截图确认返回大地图。本地恢复竖向滚动、延迟尖刺、按钮开口、两层炮弹、追赶大锯和换边挡板。首轮浏览器正常路线通过，直冲炮弹失败，走原右侧迷宫通道被锯追上；修正起始尖刺显露条件后，当前版本连续过五关至2-13-1，原生方向键/持续上键/松键/R、初始地形掩码零差异、222条路线及弹体回归通过。相机、触发/速度/时序、碰撞、动态全像素、人物/烟/HUD/地图和手机仍未验收，继续所有剩余主线。\n")
print({"frozen_files": len(hashes), "continuous_successor": continuous["successor"],
       "source_fifth_passed": True, "local_fifth_passed": True, "ready_for_1_to_1": False})
