"""Hourly connection check (owner, 2026-12-06: Meta invalidated both tokens on 5 Dec and nobody noticed for 1.5 days).

Checks the Instagram publishing token (IG_TOKEN) and the Meta ads token (META_ADS_TOKEN). When one fails it opens ONE
GitHub issue (e-mail to the owner) and keeps it open; when both work again it closes that issue with a note.
Tokens are never printed.
"""
import json
import os
import subprocess
import urllib.error
import urllib.request

TITLE = "⚠️ Instagram/Facebook bağlantısı koptu"


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r), None
    except urllib.error.HTTPError as e:
        try:
            return None, json.loads(e.read()).get("error", {}).get("message", str(e.code))
        except Exception:
            return None, f"HTTP {e.code}"
    except Exception as e:
        return None, str(e)[:120]


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True).stdout.strip()


def main():
    problems = []
    ig = os.environ.get("IG_TOKEN", "")
    _, err = get(f"https://graph.instagram.com/me?fields=username&access_token={ig}") if ig else (None, "anahtar yok")
    if err:
        problems.append(f"- Instagram paylaşım anahtarı çalışmıyor: {err}")
    ads = os.environ.get("META_ADS_TOKEN", "")
    _, err = get(f"https://graph.facebook.com/v26.0/me?access_token={ads}") if ads else (None, "anahtar yok")
    if err:
        problems.append(f"- Reklam (Meta) anahtarı çalışmıyor: {err}")

    open_issue = gh("issue", "list", "--state", "open", "--search", f'"{TITLE}" in:title', "--json", "number",
                    "--jq", ".[0].number")
    if problems:
        print("::warning::" + " | ".join(problems))
        if not open_issue:
            gh("issue", "create", "--title", TITLE, "--body",
               "Otomatik bağlantı kontrolü bir sorun buldu:\n\n" + "\n".join(problems) +
               "\n\nNe yapmalı: Chrome'da Facebook'a giriş yap, sonra Claude'a \"bağlantı koptu, yenile\" yaz.\n"
               "Bu sırada paylaşımlar kaybolmaz, kuyrukta bekler.")
    elif open_issue:
        gh("issue", "close", open_issue, "--comment", "Bağlantı tekrar çalışıyor ✅")
        print("connections OK, issue closed")
    else:
        print("connections OK")


if __name__ == "__main__":
    main()
