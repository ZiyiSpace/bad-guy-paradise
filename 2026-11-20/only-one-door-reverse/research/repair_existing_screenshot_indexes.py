"""Connect existing evidence references to retained PNGs; do not change wins."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESEARCH = ROOT / "research"
RAW = RESEARCH / "poki-live"
catalog_path = ROOT / "outputs/levels.json"
catalog = json.loads(catalog_path.read_text())
live = json.loads((RESEARCH / "poki-live-observations.json").read_text())
paths = [Path(p) for p in subprocess.check_output(["rg","--files",str(RAW)],text=True).splitlines()
         if p.endswith(".png")]
by_name = {}
for p in paths:
    by_name.setdefault(p.name,[]).append(p)
report = []
for level in catalog["levels"]:
    for evidence in level["evidence"]:
        if evidence.get("source_id") != "POKI-LIVE" or not evidence.get("original_success_observed"):
            continue
        if evidence.get("screenshots") and evidence.get("build_id"):
            continue
        found, visited = set(), set()
        def valid(p):
            return p.is_file() and p.resolve().is_relative_to(RAW.resolve())
        def collect(node, base):
            if isinstance(node,str):
                if node.endswith((".png",".json")):
                    candidates = [base/node,RESEARCH/node,ROOT/node]
                    actual = next((p for p in candidates if valid(p)),None)
                    if actual and actual.suffix == ".png":
                        found.add(actual.resolve())
                    elif actual and actual.suffix == ".json":
                        visit(actual)
                    elif node.endswith(".png") and len(by_name.get(Path(node).name,[])) == 1:
                        found.add(by_name[Path(node).name][0].resolve())
                elif node.startswith(("poki2-","poki4-")):
                    found.update(p.resolve() for p in paths if p.name.startswith(node+"-"))
            elif isinstance(node,list):
                for child in node:
                    collect(child,base)
            elif isinstance(node,dict):
                for key, child in node.items():
                    if key not in ("records","frames"):
                        collect(child,base)
        def visit(p):
            p=p.resolve()
            if p in visited or not p.is_relative_to(RESEARCH.resolve()):
                return
            visited.add(p)
            collect(json.loads(p.read_text()),p.parent)
        for file in evidence.get("files",[]):
            p=ROOT/file
            if p.is_file() and p.suffix == ".json" and p.resolve().is_relative_to(RESEARCH.resolve()):
                visit(p)
            elif p.suffix == ".png" and valid(p):
                found.add(p.resolve())
        observation = next(x for x in live["levels"] if x["id"] == level["id"])
        collect(observation,RESEARCH)
        assert found, level["id"]
        screenshots = sorted(str(p.relative_to(ROOT)) for p in found)
        hashes = {}
        for filename in screenshots:
            content=(ROOT/filename).read_bytes()
            assert content.startswith(b"\x89PNG\r\n\x1a\n"),filename
            hashes[filename]=hashlib.sha256(content).hexdigest()
        evidence["screenshots"] = screenshots
        evidence.setdefault("build_id",live["build_id"])
        evidence["screenshot_index_basis"] = "Existing referenced source JSONs and capture prefixes; PNGs already retained in research/poki-live."
        evidence["build_id_basis"] = "Shared original-play session build recorded by research/poki-live-observations.json."
        report.append({"id":level["id"],"kind":evidence["kind"],"screenshots":len(screenshots),
                       "sha256":hashes,"source_jsons":[str(p.relative_to(ROOT)) for p in sorted(visited)]})
catalog_path.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+"\n")
(RESEARCH / "existing-screenshot-index-repair.json").write_text(json.dumps({
    "method":"Recover missing index fields from already referenced retained evidence; no source outcomes, raw captures or acceptance checks changed.",
    "repairs":report,"ready_for_1_to_1":False},ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"repaired_entries":len(report),"ids":[r["id"] for r in report],
                  "png_links":sum(r["screenshots"] for r in report)}))
