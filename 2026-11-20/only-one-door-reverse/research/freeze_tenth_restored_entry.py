"""Freeze the independently observed restored Invert entry, not a passage."""
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path
from PIL import Image

RESEARCH=Path(__file__).resolve().parent
RAW=RESEARCH/"poki-live/part-two-tenth-door-raw"
RAW.mkdir(exist_ok=True)
source=Path("/tmp/poki-current-restored.png")
image=Image.open(source).convert("RGB")
palette=Counter(image.getdata()).most_common(5)
dest=RAW/"poki2-tenth1-restored-entry-native.png"
shutil.copyfile(source,dest)
sample=RAW/"poki2-tenth1-restored-entry-960.png"
image.resize((960,540),Image.Resampling.NEAREST).save(sample)
session=json.loads(Path("/tmp/stair-browser-session.json").read_text())
entry={
    "id":"2-10-1","source_passed":False,"replica_passed":False,"ready_for_1_to_1":False,
    "method":"Visible chapter-map navigation and ordinary Space keyboard events; later independent visible canvas PNG. No original engine or storage reads.",
    "observed":"Invert selected in Part II; one filled progress box, upside-down left live actor below a horizontal purple block and a right inverted door. No movement or jump input sent after entry.",
    "native_size":list(image.size),"visible_palette_candidates":[[list(rgb),count] for rgb,count in palette],
    "task_space":session["spaceId"],"page":session["original"],
    "files":[{"file":str(p.relative_to(RESEARCH)),"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
             for p in [dest,sample]],
    "limits":"Restored entry only, no tenth-room passage or exact1:1 evidence."
}
(RESEARCH/"poki-part-two-tenth-restored-entry.json").write_text(json.dumps(entry,ensure_ascii=False,indent=2)+"\n")
path=RESEARCH/"poki-part-two-ninth-checkpoint.json"
checkpoint=json.loads(path.read_text())
checkpoint["current_original"]={
    "task_space":session["spaceId"],"page":session["original"],
    "url":"https://poki.com/zh/g/level-devil","state":entry["observed"],
    "restoration_evidence":"poki-part-two-tenth-restored-entry.json"}
checkpoint["pending"] += (
    " 不跳折返挡块的本地对照仅观察4秒受阻存活；左上假阶对照落回252行，未继续到死亡，"
    "不能当作原作同输入死法已完全匹配。")
path.write_text(json.dumps(checkpoint,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"entry":entry["id"],"space":session["spaceId"],"palette":entry["visible_palette_candidates"],
                  "source_passed":False},ensure_ascii=False))
