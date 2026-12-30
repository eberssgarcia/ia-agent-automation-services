"""Publish only aggregate metrics. Raw Karate traces remain on the runner."""
import html
import json
import os
from pathlib import Path
from string import Template
from urllib.parse import urlsplit
from xml.etree import ElementTree

from pipeline import API, validate

OUTPUT = API / "target/quality-report"
TEMPLATES = Path(__file__).parent / "templates"


def origin(url):
    try:
        parts = urlsplit(url)
        if parts.scheme in ("https", "http") and parts.hostname:
            return f"{parts.scheme}://{parts.hostname}" + (f":{parts.port}" if parts.port else "")
    except ValueError:
        pass
    return "Unavailable"


def metrics(directory):
    total = failed = skipped = 0
    for path in directory.glob("*.xml"):
        for case in ElementTree.parse(path).iter("testcase"):
            total += 1
            failed += case.find("failure") is not None or case.find("error") is not None
            skipped += case.find("skipped") is not None
    summary = directory / "karate-summary-json.txt"
    duration = json.loads(summary.read_text())["elapsedTime"] if summary.exists() else None
    return total, total - failed - skipped, failed, skipped, duration


def generate(values, directory=API / "target/karate-reports", output=OUTPUT):
    env, suite = validate(values["ENVIRONMENT"], values["TEST_SUITE"])
    config = API / f"src/test/resources/config/{env.lower()}.json"
    url = values.get(env + "_BASE_URL") or json.loads(config.read_text())["baseUrl"]
    total, passed, failed, skipped, duration = metrics(directory)
    ok = values["MAVEN_OUTCOME"] == "success" and passed > 0 and failed == 0
    status = "PASSED" if ok else "FAILED"
    run = values["GITHUB_RUN_ID"]
    link = f'{values["GITHUB_SERVER_URL"]}/{values["GITHUB_REPOSITORY"]}/actions/runs/{run}' if run != 'local' else 'N/A'
    fields = {
        "Environment": env, "Test Suite": suite.upper(), "Base URL": origin(url),
        "Trigger Type": values["TRIGGER_TYPE"], "Execution ID": run,
        "Commit SHA": values.get("TEST_SHA") or values["GITHUB_SHA"], "Total Scenarios": total,
        "Passed": passed, "Failed": failed, "Skipped": skipped,
        "Pass Rate": f"{passed / total:.1%}" if total else "N/A",
        "Execution Duration": f"{duration / 1000:.3f} s" if duration is not None else "N/A",
        "Workflow URL": link,
    }
    subject = f"[{status}][{env}][{suite.upper()}] Daily API Quality Report"
    rows = "".join(f"<tr><th>{key}</th><td>{html.escape(str(value))}</td></tr>"
                   for key, value in fields.items())
    output.mkdir(parents=True, exist_ok=True)
    action = f'<a href="{html.escape(link, quote=True)}">Open workflow</a>' if run != "local" else "Local execution"
    for name in ("index.html", "email.html"):
        template = Template((TEMPLATES / name).read_text())
        (output / name).write_text(template.substitute(subject=subject, rows=rows,
                                                       action=action))
    (output / "subject.txt").write_text(subject)
    return ok


if __name__ == "__main__":
    if not generate(os.environ) and os.environ["MAVEN_OUTCOME"] == "success":
        raise SystemExit("Maven sin evidencia de escenarios exitosos")
