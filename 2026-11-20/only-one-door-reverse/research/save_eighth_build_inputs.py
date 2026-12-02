"""Keep source facts, hypotheses and unresolved original-room probes separate."""
import hashlib
import json
import shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DEST=ROOT/"poki-live/part-two-eighth-door-raw"
TEMP=Path("/tmp/poki-eighth-raw")
geometry={
    "coordinate_system":"960x540 visible pixels, not original collision data",
    "palette":{"background":[228,171,72],"solid":[40,75,140]},
    "ready_for_1_to_1":False,
    "1":{
        "initial":"poki2-eighth1-pretrigger-bounce-0-initial.png",
        "floor":[0,360,960,180],"columns":[[210,0,36,180],[390,0,36,180],[570,0,36,180],[750,0,36,180]],
        "spawn":[78,330],"door":[858,324,36,36],
        "initial_tip_bottom":195,
        "observed":"First three downward tips turn into teeth after approach. Early crossing of the last gap falls; pretrigger rebound contacts last tip and closes expanding pit.",
        "pit":{"left":678,"maximum_right":822,"opens_at_actor_x_observed":717,
               "opens_speed_pixel_estimate":450,"closes_after_last_head_contact":True},
        "bounce":{"visible_top_range":[174,330],"manual_jump_probe_changed_range":False,
                  "gravity_candidate":1800,"jump_speed_candidate":750,"fall_cap_candidate":450,
                  "exact_physics_verified":False}
    },
    "2":{
        "initial":"poki2-eighth2-independent-entry-0-released-entry.png",
        "floor":[138,468,792,72],"left_wall":[0,0,138,540],"right_wall":[930,0,30,540],
        "ceiling_bands":[[138,0,108,324],[246,0,180,180],[426,0,108,36],
                         [534,0,180,108],[714,0,180,252],[894,0,36,396]],
        "spawn":[474,438],"door":[462,30,36,42],
        "tip_order":[[912,396],[192,324],[804,252],[336,180],[624,108]],
        "observed":"Lowest right tip is reachable from initial small bounce; each head contact removes the tip. Alternating traversal reaches upper central door.",
        "bounce_height_candidates":[36,108,180,252,324,396],
        "bounce_height_candidates_are_not_collision_parameters":True
    },
    "3":{
        "initial":"poki2-eighth3-middle-return-0-initial.png",
        "floor":[0,396,960,144],
        "roof_bands":[[0,0,174,252],[174,0,108,216],[282,0,108,180],[390,0,108,144],
                      [498,0,108,108],[606,0,108,72],[714,0,108,36],[822,0,138,0]],
        "roof_teeth_bottoms":[264,228,192,156,120,84,48,12],
        "spawn":[945,366],"door":[30,360,36,36],
        "floor_contact_centers":[840,732,624,516,408,300,192],
        "final_new_contact":[588,396],
        "observed":"Right-to-left contacts remove raised floor objects and reduce the automatic bounce. After all seven, the actor runs along the floor without bouncing; a moving low object and new central contact appear. Return right to new contact, then left over moving object and through door.",
        "observed_visible_minimum_by_phase":[18,54,87,129,162,198,360,366],
        "sixth_contact_minimum_note":"Short interval before the seventh contact does not isolate the next complete bounce. Do not infer a six-pixel bounce power from this minimum.",
        "final_bounce_height_candidate":36,
        "moving_object_start_candidate":[78,384],"moving_object_speed_candidate":90,
        "exact_physics_verified":False
    }
}
(ROOT/"poki-part-two-eighth-geometry.json").write_text(json.dumps(geometry,ensure_ascii=False,indent=2)+"\n")
reference=[]
for name in ["poki-eighth4-video-sheet.png","poki-eighth4-video-sheet.json"]:
    source=Path("/tmp")/name;target=DEST/("independent-"+name)
    shutil.copy2(source,target)
    reference.append({"file":str(target.relative_to(ROOT)),"sha256":hashlib.sha256(target.read_bytes()).hexdigest()})
manifest={
    "active":"2-8-4","source_passed":["2-8-1","2-8-2","2-8-3"],
    "replica_passed":[],"ready_for_1_to_1":False,
    "quality":{
        "first":"Direct first-column approach, early pit crossing and direct third exit failed.",
        "comparison":"Different last-column timing, lowest-tip-first order, failed skip of a blended edge pixel and central return route tested against originals.",
        "revision":"Use pretrigger rebound, sample tip six pixels above bottom with proximity, and return to the newly visible central floor contact.",
        "second":"Independent two-, three- and four-box successors and separately computed PNG tip/floor removals confirm the first three original passages. Local reconstruction is pending."
    },
    "fourth":{
        "source_passed":False,"replica_passed":False,
        "visible":{"shaft":[246,714],"rows":[108,144,180,216,252,288,324,396],
                   "spawn_after_R":[474,78],"door":[462,396,36,36],"door_pedestal":[462,432,36,108]},
        "confirmed":"Automatic small bounces persist after synthetic releases, a native canvas focus click and raw native CDP keyUp for all supported movement/jump keys. ArrowDown and KeyS probes did not drop through a row.",
        "failed_or_incomplete_probes":[p.name for p in sorted(TEMP.glob("poki2-eighth4-*.json"))],
        "raw_probe_directory":str(TEMP),
        "detector_note":"Some scripts continue moving after a declared dead state and can restart or mistake particles for the actor. Do not use their phase markers alone as passage evidence.",
        "independent_reference":{"url":"https://www.bilibili.com/video/BV1wuMQ6qEec/?t=836",
                                 "method":"HTML video seeking and visible frame pixels; no game engine inspection.",
                                 "files":reference,
                                 "route_observed":"Right to614 on144, left526 on180, several right-left returns before reaching252 around604; left to246 then right558 then left246 to396; floor footholds near288,396, then central door. This is a different recording and is not a current Poki pass."},
        "remaining":"Locate current original collision/turning window without guessing hidden state. Avoid treating video or current partially successful probes as a current source passage."
    }
}
(ROOT/"poki-part-two-eighth-observation-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
checkpoint_path=ROOT/"poki-part-two-eighth-checkpoint.json"
c=json.loads(checkpoint_path.read_text())
c.update(phase="three-source-passes-build-pending-fourth-unresolved",
         geometry="poki-part-two-eighth-geometry.json",
         observation_manifest="poki-part-two-eighth-observation-manifest.json",
         counts={"canonical":114,"reference":115,"local_routes":222})
c["current_original"]["state"]="Fourth shaft remains unresolved. Latest ordinary probes can leave it dead or restarted; inspect the visible canvas before resuming. Current source passages are only first three."
c["current_local"]={"task_space":4,"page":"p8","url":"http://127.0.0.1:8775/","state":"Seventh reconstruction passed; eighth first three are still placeholders."}
c["remaining"]="Build source-passed eighth first three, current browser main/negative/R/pixel/222-route regression and registration; then resume fourth source and remaining mainline. Exact1:1 and phone remain unverified."
checkpoint_path.write_text(json.dumps(c,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"source_passed":3,"local_added":0,"references":len(reference),"exact":False}))
