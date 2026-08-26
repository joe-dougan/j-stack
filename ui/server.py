#!/usr/bin/env python3
"""Local Grok Bot–style dashboard for j-stack specialists."""
from __future__ import annotations

import json
import os
import posixpath
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "ui"
PORT = int(os.environ.get("JSTACK_UI_PORT", "8765"))
HOST = os.environ.get("JSTACK_UI_HOST", "127.0.0.1")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def catalog_payload() -> dict:
    catalog = read_json(ROOT / "catalog.json")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    catalog["version"] = version
    for skill in catalog["skills"]:
        skill_path = ROOT / ".agents" / "skills" / skill["id"] / "SKILL.md"
        skill["hasPlaybook"] = skill_path.is_file()
    for agent in catalog["subagents"]:
        cursor = ROOT / ".cursor" / "agents" / f"{agent['id']}.md"
        claude = ROOT / ".claude" / "agents" / f"{agent['id']}.md"
        agent["cursor"] = cursor.is_file()
        agent["claude"] = claude.is_file()
    return catalog


def read_playbook(kind: str, ident: str) -> dict:
    if kind == "skill":
        path = ROOT / ".agents" / "skills" / ident / "SKILL.md"
    elif kind == "agent":
        path = ROOT / ".claude" / "agents" / f"{ident}.md"
        if not path.is_file():
            path = ROOT / ".cursor" / "agents" / f"{ident}.md"
    else:
        raise FileNotFoundError(kind)
    if not path.is_file():
        raise FileNotFoundError(str(path))
    return {"id": ident, "kind": kind, "path": str(path.relative_to(ROOT)), "markdown": path.read_text(encoding="utf-8")}


MIME = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".ico": "image/x-icon",
}


class Handler(BaseHTTPRequestHandler):
    server_version = "jstack-ui/0.2"

    def log_message(self, fmt: str, *args) -> None:
        sys_stderr = __import__("sys").stderr
        sys_stderr.write("jstack-ui: " + (fmt % args) + "\n")

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code: int, payload) -> None:
        raw = json.dumps(payload, indent=2).encode("utf-8")
        self._send(code, raw, "application/json; charset=utf-8")

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path in {"/", "/index.html"}:
                self._send(200, (UI / "index.html").read_bytes(), MIME[".html"])
                return
            if path == "/api/catalog":
                self._json(200, catalog_payload())
                return
            if path == "/api/meta":
                self._json(
                    200,
                    {
                        "name": "j-stack",
                        "version": (ROOT / "VERSION").read_text(encoding="utf-8").strip(),
                        "principle": "Specialists exist. They stay idle until a task needs them.",
                    },
                )
                return
            if path.startswith("/api/skill/"):
                ident = path.rsplit("/", 1)[-1]
                self._json(200, read_playbook("skill", ident))
                return
            if path.startswith("/api/agent/"):
                ident = path.rsplit("/", 1)[-1]
                self._json(200, read_playbook("agent", ident))
                return
            if path == "/api/snapshot":
                snap = ROOT / ".jstack" / "cache" / "snapshot.txt"
                text = snap.read_text(encoding="utf-8") if snap.is_file() else ""
                self._json(200, {"text": text, "cached": snap.is_file()})
                return
            # static files from ui/
            rel = posixpath.normpath(path.lstrip("/"))
            if rel.startswith(".."):
                self._json(403, {"error": "forbidden"})
                return
            file_path = (UI / rel).resolve()
            if not str(file_path).startswith(str(UI.resolve())) or not file_path.is_file():
                self._json(404, {"error": "not found", "path": path})
                return
            self._send(200, file_path.read_bytes(), MIME.get(file_path.suffix, "application/octet-stream"))
        except FileNotFoundError as exc:
            self._json(404, {"error": str(exc)})
        except Exception as exc:  # pragma: no cover - defensive
            self._json(500, {"error": str(exc)})


def main() -> None:
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    url = f"http://{HOST}:{PORT}/"
    print(f"j-stack dashboard  {url}", flush=True)
    print("Specialists stay idle until you give one a job.", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped", flush=True)


if __name__ == "__main__":
    main()
