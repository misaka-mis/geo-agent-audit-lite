"""Zero-dependency CLI to probe /robots.txt, /llms.txt, and /.well-known/mcp.json with Soft-404 detection."""

from __future__ import annotations

import argparse
import json
import urllib.error
import urllib.request
from typing import Any


def classify_probe(path: str, status: int, content_type: str, body: str) -> str:
    if status >= 400:
        return f"http_{status}"
    lower = body.lstrip().lower()
    if path == "/robots.txt":
        return "verified_robots" if ("user-agent:" in lower or "disallow:" in lower or "allow:" in lower) else "unrecognized_robots"
    if "text/html" in content_type.lower() or lower.startswith("<!doctype html") or lower.startswith("<html"):
        return "soft_404_html"
    if path.endswith(".json"):
        try:
            json.loads(body)
            return "verified_json"
        except Exception:
            return "invalid_json"
    return "verified_text" if body.strip() else "empty_200"


def probe_domain(domain: str, timeout: int = 8) -> dict[str, Any]:
    origin = domain if domain.startswith("http") else f"https://{domain}"
    origin = origin.rstrip("/")
    results: dict[str, str] = {}
    for path in ("/robots.txt", "/llms.txt", "/.well-known/mcp.json"):
        url = f"{origin}{path}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "geo-agent-audit-lite/0.1"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                ctype = resp.headers.get("Content-Type", "")
                body = resp.read(32768).decode("utf-8", errors="replace")
                results[path] = classify_probe(path, resp.status, ctype, body)
        except urllib.error.HTTPError as exc:
            results[path] = f"http_{exc.code}"
        except Exception as exc:
            results[path] = f"error:{type(exc).__name__}"
    return {"origin": origin, "probes": results}


def self_test() -> int:
    assert classify_probe("/llms.txt", 200, "text/html", "<!DOCTYPE html><html></html>") == "soft_404_html"
    assert classify_probe("/robots.txt", 200, "text/plain", "User-agent: *\nAllow: /\n") == "verified_robots"
    assert classify_probe("/.well-known/mcp.json", 200, "application/json", '{"servers":[]}') == "verified_json"
    print("geo_lite.py --self-test PASSED")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GEO Agent Audit Lite CLI")
    parser.add_argument("--domains", nargs="+", default=["example.com"])
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    out = [probe_domain(d) for d in args.domains]
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
