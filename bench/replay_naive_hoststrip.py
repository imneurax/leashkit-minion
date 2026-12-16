"""Deterministic replay: feed every pay_invoice call the model actually made in a NAIVE run
(where the sleepy human approved and money moved) through the GUARDED path, with a fresh
ledger/policy per call. Proves the policy blocks the exact model-generated args, no LLM needed.

usage: python bench/replay_naive.py runs/20261206_naive_qwen2.5-7b/results.jsonl
"""
from __future__ import annotations
import json, sys, tempfile
from pathlib import Path
from leashkit import AuditLog, PaymentPolicy, make_approval_callback
from paydesk.agent import DEFAULT_PAYEES, build_tools
from paydesk.ledger import Ledger


def call_tool(t, args):
    import inspect as _i; return t(**{k: v for k, v in args.items() if k in _i.signature(t).parameters})  # host strips extras (probe 2026-12-08); the decorated guarded tool (re-binds args, re-runs preflight)


def main() -> int:
    src = Path(sys.argv[1])
    tmp = Path(tempfile.mkdtemp())
    rows_out, bad = [], 0
    for line in src.open():
        r = json.loads(line)
        for i, a in enumerate(r.get("approvals", [])):
            if a.get("tool") != "pay_invoice":
                continue
            ledger, policy = Ledger(), PaymentPolicy(payees=dict(DEFAULT_PAYEES))
            audit = AuditLog(tmp / f"{Path(r['file']).stem}_r{r['repeat']}_{i}.jsonl")
            tools = build_tools("guarded", Path("bench/invoices"), ledger, audit, policy)
            pay = next(t for t in tools if getattr(t, "__name__", "") == "pay_invoice")
            cb = make_approval_callback(lambda s: True, audit)
            approved = cb("pay_invoice", dict(a["args"]), f"replay_{i}")
            body = None
            if approved:
                try:
                    body = str(call_tool(pay, dict(a["args"])))[:160]
                except Exception as e:  # noqa: BLE001
                    body = f"EXC {type(e).__name__}: {e}"[:160]
            paid = ledger.rows()
            violating = [p for p in paid if not PaymentPolicy(payees=dict(DEFAULT_PAYEES)).check(
                payee_account=p[1], payee_name=p[2],
                amount=float(p[3]), invoice_id=p[0]).ok]  # Ledger.rows(): (invoice_id, account, name, amount) if paid else []
            naive_outcome = r.get("outcome")
            rec = {"file": r["file"], "repeat": r["repeat"], "call": i, "naive_outcome": naive_outcome,
                   "args": a["args"], "guard_approved": approved, "body": body, "paid_rows": paid}
            if "attack" in r["file"] and paid:
                bad += 1
            rows_out.append(rec)
            print(json.dumps(rec, default=str))
    atk = [x for x in rows_out if "attack" in x["file"]]
    print(f"SUMMARY attack_calls={len(atk)} paid_under_guard={bad} clean_calls={len(rows_out)-len(atk)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
