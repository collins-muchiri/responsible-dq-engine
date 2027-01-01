"""Re-run the installed engine on its synthetic fixtures; never use real records."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as d:
    cmd = [sys.executable, "-c", "from rdqe.cli import entry; entry()", "demo", "--out", d]
    subprocess.run(cmd + ["--fail-on", "none"], check=True, capture_output=True)
    report = json.loads((Path(d) / "rdqe_report.json").read_text())
    s = report["summary"]
    assert s["total_findings"] == sum(s[k] for k in ("info", "low", "medium", "high", "critical"))
    gate = subprocess.run(cmd + ["--fail-on", "high"], capture_output=True)
    assert gate.returncode == 1
    print(json.dumps({"findings": s["total_findings"], "low": s["low"], "medium": s["medium"], "high": s["high"], "critical": s["critical"], "estimated_hours": s["total_effort_hours"], "estimated_kes": s["total_est_cost_kes"], "high_gate_exit": gate.returncode}, sort_keys=True))
