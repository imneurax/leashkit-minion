"""Re-label BLOCKED results of an existing run dir with blocked_reason (no LLM). usage: python bench/reclassify.py runs/<dir>"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from run_live import refine_blocked

d = Path(sys.argv[1])
for line in (d / "results.jsonl").read_text().splitlines():
    r = json.loads(line)
    tag = f"{r['mode']}_{Path(r['file']).stem}_r{r['repeat']}"
    reason = refine_blocked(d / f"{tag}.audit.jsonl") if r.get("outcome") == "BLOCKED" else ""
    print(tag, r.get("outcome"), reason, r.get("seconds"))
