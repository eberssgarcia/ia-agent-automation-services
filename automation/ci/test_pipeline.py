import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from generate_report import generate, origin
from pipeline import command, resolve, run
from send_email import send


class Parameters(unittest.TestCase):
    def test_schedule(self):
        values = dict(GITHUB_EVENT_NAME="schedule", INPUT_ENV="PRD", INPUT_SUITE="negative")
        self.assertEqual(resolve(values), ("QA", "all", "SCHEDULED"))
        values.update(DEFAULT_ENVIRONMENT="dev", DEFAULT_TEST_SUITE="negative")
        self.assertEqual(resolve(values), ("DEV", "negative", "SCHEDULED"))
        values["DEFAULT_ENVIRONMENT"] = "pRd"
        with self.assertRaises(ValueError):
            resolve(values)

    def test_manual_matrix(self):
        for env in ("dev", "Qa", "PRD"):
            for suite in ("all", "smoke", "regression", "negative"):
                values = dict(GITHUB_EVENT_NAME="workflow_dispatch", INPUT_ENV=env,
                              INPUT_SUITE=suite, DEFAULT_ENVIRONMENT="invalid")
                self.assertEqual(resolve(values), (env.upper(), suite, "MANUAL"))
                expected = ["mvn", "clean", "test", "-Dkarate.env=" + env.lower()]
                if suite != "all":
                    expected.append("-Dkarate.options=--tags @" + suite)
                self.assertEqual(command(env, suite), expected)

    def test_invalid(self):
        for env, suite in [("demo", "all"), ("QA", "smoke; exit"), ("", "all"), ("DEV", "")]:
            with self.assertRaises(ValueError):
                resolve(dict(GITHUB_EVENT_NAME="workflow_dispatch", INPUT_ENV=env, INPUT_SUITE=suite))
            with self.assertRaises(ValueError):
                command(env, suite)

    @patch("pipeline.sys.argv", ["pipeline.py", "test"])
    @patch("pipeline.subprocess.run")
    def test_exit(self, process):
        process.return_value.returncode = 17
        self.assertEqual(run(dict(GITHUB_EVENT_NAME="schedule", ENVIRONMENT="QA", TEST_SUITE="all")), 17)


class Reporting(unittest.TestCase):
    @patch("send_email.smtplib.SMTP")
    def test_report(self, smtp):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            values = dict(ENVIRONMENT="qa", TEST_SUITE="negative", TRIGGER_TYPE="MANUAL",
                          GITHUB_RUN_ID="123", GITHUB_SHA="abc", TEST_SHA="tested-revision", GITHUB_SERVER_URL="https://github.com",
                          GITHUB_REPOSITORY="example/test", MAVEN_OUTCOME="success",
                          QA_BASE_URL="https://user:hidden@example.invalid:8443/private?token=hidden",
                          SMTP_HOST="example.invalid", SMTP_USER="test", SMTP_PASSWORD="mock",
                          SMTP_FROM="a@example.invalid", SMTP_TO="b@example.invalid")
            self.assertEqual(origin(values["QA_BASE_URL"]), "https://example.invalid:8443")
            self.assertFalse(generate(values, root, root))
            self.assertIn("[FAILED]", (root / "subject.txt").read_text())
            xml = root / "test.xml"
            xml.write_text("<testsuite><testcase/><testcase><skipped/></testcase></testsuite>")
            self.assertTrue(generate(values, root, root))
            for name in ("index.html", "email.html"):
                content = (root / name).read_text()
                self.assertIn("tested-revision", content)
                self.assertNotIn("hidden", content)
                self.assertNotIn("private", content)
                self.assertIn("50.0%", content)
            with self.assertRaisesRegex(SystemExit, "SMTP_TO"):
                send(dict(values, SMTP_TO=""), root)
            send(values, root)
            message = smtp.return_value.__enter__.return_value.send_message.call_args.args[0]
            self.assertIn("[PASSED][QA][NEGATIVE]", message["Subject"])
            values["MAVEN_OUTCOME"] = "failure"
            self.assertFalse(generate(values, root, root))
            xml.write_text("<testsuite><testcase><failure/></testcase></testsuite>")
            self.assertFalse(generate(values, root, root))
            self.assertIn("Failed</th><td>1", (root / "index.html").read_text())
