"""termbase-builder 回归：示例库结构校验、ID 唯一、证据关联、正文词形扫描。"""
from __future__ import annotations

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, "examples", "demo")
PY = sys.executable


def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print(f"  ok  {message}")


def run(*args):
    proc = subprocess.run([PY, *args], cwd=ROOT, capture_output=True, text=True)
    if proc.returncode != 0:
        raise AssertionError(proc.stdout + proc.stderr)
    return json.loads(proc.stdout)


def test_validate():
    result = run(os.path.join(ROOT, "scripts", "termbase.py"), "validate", DEMO)
    check(result["status"] == "ok", "示例库结构校验通过")
    check(result["terms"] == 6 and result["evidence"] == 8, "6 条术语 / 8 条证据")


def test_evidence_links():
    terms = json.load(open(os.path.join(DEMO, "terms.json"), encoding="utf-8"))["terms"]
    evidence = {e["id"] for e in json.load(open(os.path.join(DEMO, "evidence.json"), encoding="utf-8"))["evidence"]}
    check(all(t["evidence_ids"] for t in terms), "每条术语至少 1 条证据")
    check(all(set(t["evidence_ids"]) <= evidence for t in terms), "证据引用无悬空")


def test_apply():
    result = run(os.path.join(ROOT, "scripts", "termbase.py"), "apply",
                 os.path.join(DEMO, "terms.json"),
                 os.path.join(DEMO, "source-cards", "S1.md"))
    check(result["in_text"] >= 4, "正文扫描命中至少 4 条术语")


def main():
    tests = [test_validate, test_evidence_links, test_apply]
    for test in tests:
        print(f"[{test.__name__}]")
        test()
    print(f"\n{len(tests)}/{len(tests)} passed")


if __name__ == "__main__":
    main()
