"""Resolve GitHub events and execute Maven without a shell."""
import os
import subprocess
import sys
from pathlib import Path

API = Path(__file__).resolve().parents[1] / "api"


def validate(environment, suite):
    environment = environment.upper()
    if environment not in ("DEV", "QA", "PRD"):
        raise ValueError("Ambiente inválido. Use DEV, QA o PRD")
    if suite not in ("all", "smoke", "regression", "negative"):
        raise ValueError("Suite inválida. Use all, smoke, regression o negative")
    return environment, suite


def resolve(values):
    event = values["GITHUB_EVENT_NAME"]
    if event == "schedule":
        env, suite = validate(values.get("DEFAULT_ENVIRONMENT") or "QA",
                              values.get("DEFAULT_TEST_SUITE") or "all")
        if env == "PRD":
            raise ValueError("PRD programado bloqueado")
        return env, suite, "SCHEDULED"
    if event == "workflow_dispatch":
        env, suite = validate(values.get("INPUT_ENV", ""), values.get("INPUT_SUITE", ""))
        return env, suite, "MANUAL"
    raise ValueError("Evento no permitido")


def command(environment, suite):
    env, suite = validate(environment, suite)
    args = ["mvn", "clean", "test", f"-Dkarate.env={env.lower()}"]
    if suite != "all":
        args.append(f"-Dkarate.options=--tags @{suite}")
    return args


def run(values):
    env, suite, trigger = resolve(values)
    if sys.argv[1] == "resolve":
        with open(values["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"environment={env}\nslug={env.lower()}\nsuite={suite}\ntrigger={trigger}", file=output)
        return 0
    if sys.argv[1] != "test":
        raise ValueError("Use resolve o test")
    if (env, suite) != (values["ENVIRONMENT"], values["TEST_SUITE"]):
        raise ValueError("Parámetros distintos del ambiente aprobado")
    return subprocess.run(command(env, suite), cwd=API, check=False).returncode


if __name__ == "__main__":
    try:
        sys.exit(run(os.environ))
    except ValueError as error:
        sys.exit(str(error))
