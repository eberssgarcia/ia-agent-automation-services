"""Local contract fixture. No requests to public services."""
import os
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from xml.etree import ElementTree

from pipeline import API, command


class Users(BaseHTTPRequestHandler):
    def do_GET(self):
        self.server.paths.append(self.path)
        existing = self.path == "/users/1"
        self.send_response(200 if existing else 404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"id":1,"name":"A","username":"a","email":"a@example.invalid"}'
                         if existing else b'{}')

    def log_message(self, *args):
        pass


def check(server, args, key, count, requests, error=None):
    server.paths = []
    env = dict(os.environ, DEV_BASE_URL="invalid", QA_BASE_URL="invalid", PRD_BASE_URL="invalid")
    env[key] = f"http://127.0.0.1:{server.server_port}"
    result = subprocess.run(args, cwd=API, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    print(args, result.returncode, server.paths, flush=True)
    assert len(server.paths) == requests, result.stdout[-1800:]
    if error:
        assert result.returncode == 1 and error in result.stdout, result.stdout[-1800:]
        return
    assert result.returncode == 0, result.stdout[-1800:]
    reports = (API / "target/karate-reports").glob("features.*.xml")
    assert sum(len(ElementTree.parse(p).findall("testcase")) for p in reports) == count


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 0), Users) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        base = ["mvn", "clean", "test"]
        check(server, base + ["-Dkarate.env=bad"], "QA_BASE_URL", 0, 0, "Ambiente no permitido")
        check(server, command("prd", "smoke"), "PRD_BASE_URL", 0, 0, "PRD bloqueado")
        check(server, base + ["-Dkarate.options=--tags @absent"], "QA_BASE_URL", 0, 0, "no seleccionó")
        check(server, base + ["-Dkarate.env=DEV"], "DEV_BASE_URL", 5, 5)
        check(server, command("dev", "smoke"), "DEV_BASE_URL", 1, 1)
        check(server, command("qa", "negative"), "QA_BASE_URL", 1, 1)
        check(server, command("qa", "regression"), "QA_BASE_URL", 4, 5)
        check(server, base, "QA_BASE_URL", 5, 5)
        server.shutdown()
