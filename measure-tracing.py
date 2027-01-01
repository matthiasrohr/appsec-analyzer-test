#!/usr/bin/env python3
"""Measure the analyzer's request tracing (REQ-049) on a saved assessment; trial branch only.

Writes two copies of the saved assessment in results/: `control` with the entry points today's analyzer
finds for it, and `traced` with the runtime tests the step works out on top. Nothing else differs, so a
verification of both shows what the step changes.

  measure-tracing.py TARGET ANALYZER_CHECKOUT SOURCE OUT [--usd 0.75] [--limit N] [--fake]
"""
import argparse
import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import yaml

ap = argparse.ArgumentParser()
ap.add_argument("assessment", type=Path)
ap.add_argument("analyzer", type=Path)
ap.add_argument("source", type=Path)
ap.add_argument("out", type=Path)
ap.add_argument("--usd", type=float, default=0.75)
ap.add_argument("--only", default="", help="comma-separated findings to trace; empty: all")
ap.add_argument("--fake", action="store_true", help="no model call: check the selection and the packets")
opts = ap.parse_args()
sys.path[:0] = [str(opts.analyzer.resolve()), str(opts.analyzer.resolve() / "scripts")]

from analyzers.route_inventory import build_inventory  # noqa: E402
from model import request_tracing  # noqa: E402
from model.build_threat_model_yaml import build_attack_surface  # noqa: E402
from model.finding_routes import add_handler_routes  # noqa: E402
from orchestrator import orchestration_controller as controller  # noqa: E402
from orchestrator.assessment_workspace import Namespaces  # noqa: E402
from runtime.analyst_host import HostReply  # noqa: E402
from runtime.assessment_jobs import AssessmentBudget, AssessmentJobs  # noqa: E402
from runtime.multi_repo_scope import admit  # noqa: E402

model = yaml.safe_load(opts.assessment.read_text())
root = opts.source.resolve()
opts.out.mkdir(parents=True, exist_ok=True)
inventory = build_inventory(root)
surface, _ = build_attack_surface(inventory)
for threat in model["threats"]:
    for row in [threat, *(threat.get("instances") or [])]:
        row.pop("route_ids", None)
add_handler_routes(model["threats"], inventory["routes"], surface, root)
model["attack_surface"] = surface
(opts.out / "control.yaml").write_text(yaml.safe_dump(model, sort_keys=False, allow_unicode=True))

work = Path(tempfile.mkdtemp(prefix="tracing-"))
scope = admit([str(root)], str(work / "out"), minimum=1)
rid, files = scope.repositories[0].repository_id, scope.repositories[0].files


def cited(rows):
    places = [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []
    return [{**row, "repository_id": rid} for row in places if row.get("file") in files]


components = [
    {
        **{k: v for k, v in row.items() if k != "threat_ids"},
        "repository_ids": [rid],
        "paths": [
            {"repository_id": rid, "path": p, "sha256": hashlib.sha256(files[p]).hexdigest()}
            for p in row["paths"]
            if p in files
        ],
    }
    for row in model["components"]
]
flows = [{**row, "evidence": cited(row.get("evidence"))} for row in model.get("data_flows") or []]
controls = [{"component_ids": [], **row, "evidence": cited(row.get("evidence"))} for row in model.get("security_controls") or []]
chosen = set(filter(None, opts.only.split(",")))
subset = {**model, "threats": [t for t in model["threats"] if not chosen or t["id"] in chosen]}
(work / "threat-model.yaml").write_text(yaml.safe_dump(subset))
(work / ".route-inventory.json").write_text(json.dumps(inventory))
(work / ".threats-merged.json").write_text(json.dumps({"threats": [{"t_id": t["id"]} for t in subset["threats"]]}))
packets = []


class Fake:
    def invoke(self, system, prompt, schema, timeout_s, should_stop):
        packets.append(len(system) + len(prompt))
        return HostReply(dict(action="complete", reads=[], artifact={"findings": []}), 0.0)


profile = yaml.safe_load((opts.analyzer / "data/model-profiles/claude.yaml").read_text())
if opts.fake:
    factory = lambda role, ceiling: Fake()  # noqa: E731
else:
    hosts = controller._assessment_cli_host_factory(work)
    factory = lambda role, ceiling: hosts(role, "claude-sonnet-5-5", ceiling)  # noqa: E731
budget = AssessmentBudget(60, opts.usd, 300, 1800, max_parallel=3)
jobs = AssessmentJobs(scope, work / "jobs", budget, factory, lambda: False, lambda: None)
controller._assessment_request_tracing(
    scope, jobs, Namespaces(scope), work, root,
    architecture={"components": {"components": components}, "data_flows": {"data_flows": flows}},
    controls=controls, progress=lambda text: print(text, flush=True),
)
contexts = {
    row["t_id"]: row["verification_context"]
    for row in json.loads((work / ".threats-merged.json").read_text())["threats"]
    if "verification_context" in row
}
traced = copy.deepcopy(model)
for threat in traced["threats"]:
    if threat["id"] in contexts:
        threat["verification_context"] = contexts[threat["id"]]
(opts.out / "traced.yaml").write_text(yaml.safe_dump(traced, sort_keys=False, allow_unicode=True))
groups = request_tracing.findings_to_trace(subset, inventory["routes"], root, Namespaces(scope).split)
sent = [row["key"] for rows in groups.values() for row in rows]
report = {"sent": sent, "answered": sorted(contexts), "usage": budget.role_usage(), "gaps": jobs.gaps,
          "packet_bytes": packets, "jobs": len(groups)}
(opts.out / "tracing.json").write_text(json.dumps(report, indent=2, default=str) + "\n")
print(json.dumps(report, default=str))
