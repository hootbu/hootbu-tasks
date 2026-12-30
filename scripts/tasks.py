import argparse
import fcntl
import json
import re
import subprocess
import sys
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse

PORT = 4747
BASE = f"http://127.0.0.1:{PORT}"
ROOT = Path.home() / "Desktop" / "Hootbu-Tasks"
MD = "gorevler.md"
LAUNCHER = "Siteyi Aç.command"
SITE = Path(__file__).resolve().parent.parent / "templates" / "site.html"

STEP = re.compile(r"^- \[([ x])\] (S?\d+(?:\.\d+)?)- (.+)$")
ITEM = re.compile(r"^### (✅ )?(?:(\d+)- )?(.+)$")
TAG = re.compile(r"^\[([^\]]+)\] ")
HELP = "(sizden yardım gereken madde)"
MINE = "(burası sizin yapmanız gereken kısım)"
QUESTIONS = "Sorulacaklar"


def parse(text):
    doc = {"title": "", "groups": []}
    errors, seen, item = [], set(), None
    for no, line in enumerate(text.splitlines(), 1):
        if line.startswith("# "):
            doc["title"] = line[2:].strip()
        elif line.startswith("## "):
            name = line[3:].strip()
            doc["groups"].append({"name": name, "questions": name == QUESTIONS, "items": []})
            item = None
        elif match := ITEM.match(line):
            if not doc["groups"]:
                errors.append(f"satır {no}: madde bir grubun (##) altında değil")
                continue
            title, tags = match[3], []
            while tag := TAG.match(title):
                tags.append(tag[1])
                title = title[tag.end():]
            item = {
                "no": match[2],
                "title": title.replace(HELP, "").strip(),
                "tags": tags,
                "help": HELP in title,
                "quote": "",
                "steps": [],
            }
            doc["groups"][-1]["items"].append(item)
        elif line.startswith("> ") and item:
            item["quote"] = f"{item['quote']} {line[2:].strip()}".strip()
        elif line.startswith("- ["):
            match = STEP.match(line)
            if not match or not item:
                errors.append(f"satır {no}: adım okunamadı: {line}")
                continue
            if match[2] in seen:
                errors.append(f"satır {no}: {match[2]} numarası iki kez kullanılmış")
            seen.add(match[2])
            item["steps"].append({
                "id": match[2],
                "text": match[3].replace(MINE, "").strip(),
                "mine": MINE in match[3],
                "done": match[1] == "x",
            })
    if not seen:
        errors.append("hiç adım yok")
    return doc, errors


def mark(text, step_id, done):
    lines, found = text.splitlines(), False
    for i, line in enumerate(lines):
        match = STEP.match(line)
        if match and match[2] == step_id:
            lines[i] = f"- [{'x' if done else ' '}] {match[2]}- {match[3]}"
            found = True
    if not found:
        raise KeyError(step_id)
    heads = [i for i, line in enumerate(lines) if line.startswith("### ")]
    for head in heads:
        states = []
        for line in lines[head + 1:]:
            if line.startswith("#"):
                break
            if match := STEP.match(line):
                states.append(match[1] == "x")
        bare = lines[head][4:].removeprefix("✅ ")
        lines[head] = f"### {'✅ ' if states and all(states) else ''}{bare}"
    return "\n".join(lines) + "\n"


def read(folder):
    with open(folder / MD, encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_SH)
        return f.read()


def tick(folder, step_ids, done):
    with open(folder / MD, "r+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        text = f.read()
        for step_id in step_ids:
            text = mark(text, step_id, done)
        f.seek(0)
        f.write(text)
        f.truncate()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, status, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def trusted(self):
        return self.headers.get("Host") == f"127.0.0.1:{PORT}" and self.headers.get("Origin", BASE) == BASE

    def folder(self, name):
        return next((d for d in ROOT.iterdir() if d.name == name and (d / MD).is_file()), None)

    def do_GET(self):
        if not self.trusted():
            return self.send(403, {"error": "izin yok"})
        url = urlparse(self.path)
        if url.path == "/ping":
            return self.send(200, {"app": "hootbu-tasks"})
        if url.path == "/":
            return self.send(200, SITE.read_bytes(), "text/html")
        if url.path == "/api":
            folder = self.folder(parse_qs(url.query).get("liste", [""])[0])
            if folder:
                return self.send(200, parse(read(folder))[0])
        self.send(404, {"error": "bulunamadı"})

    def do_POST(self):
        if not self.trusted() or self.headers.get("Content-Type") != "application/json":
            return self.send(403, {"error": "izin yok"})
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        folder = self.folder(body["liste"])
        if not folder:
            return self.send(404, {"error": "bulunamadı"})
        try:
            tick(folder, [body["id"]], body["done"])
        except KeyError:
            return self.send(404, {"error": "adım yok"})
        self.send(200, parse(read(folder))[0])


def running():
    try:
        with urllib.request.urlopen(f"{BASE}/ping", timeout=1) as response:
            return json.load(response).get("app") == "hootbu-tasks"
    except (OSError, ValueError):
        return False


def open_site(folder, browser):
    errors = parse(read(folder))[1]
    if errors:
        sys.exit("\n".join(errors))
    launcher = folder / LAUNCHER
    launcher.write_text(
        f'#!/bin/zsh\npython3 "{Path(__file__).absolute()}" open "${{0:A:h}}" --browser\n', encoding="utf-8"
    )
    launcher.chmod(0o755)
    if not running():
        subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), "serve"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        for _ in range(30):
            time.sleep(0.1)
            if running():
                break
        else:
            sys.exit(f"Sunucu açılamadı, {PORT} portu başka bir programda olabilir.")
    url = f"{BASE}/?liste={quote(folder.name)}"
    if browser:
        subprocess.run(["open", url], check=True)
    print(url)


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("serve")
    site = commands.add_parser("open")
    site.add_argument("folder", type=Path)
    site.add_argument("--browser", action="store_true")
    for name in ("tick", "untick"):
        command = commands.add_parser(name)
        command.add_argument("folder", type=Path)
        command.add_argument("ids", nargs="+")
    args = parser.parse_args()
    if args.command == "serve":
        ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    folder = args.folder.expanduser().resolve()
    if folder.parent != ROOT.resolve():
        sys.exit(f"Klasör {ROOT} altında olmalı.")
    if args.command == "open":
        open_site(folder, args.browser)
    else:
        try:
            tick(folder, args.ids, args.command == "tick")
        except KeyError as error:
            sys.exit(f"{error.args[0]} numaralı adım yok, hiçbir şey değişmedi.")


if __name__ == "__main__":
    main()
