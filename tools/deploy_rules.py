"""يرفع firestore.rules لمشروع Firebase من Google Cloud Shell بأمر واحد:

    curl -sL https://raw.githubusercontent.com/Mohamedsharaf26/family-chat/main/tools/deploy_rules.py | python3
"""
import json
import subprocess
import urllib.error
import urllib.request

PROJECT = "family-chat-cfdc7"
RULES_URL = "https://raw.githubusercontent.com/Mohamedsharaf26/family-chat/main/firestore.rules"
API = f"https://firebaserules.googleapis.com/v1/projects/{PROJECT}"
RELEASE = f"projects/{PROJECT}/releases/cloud.firestore"


def call(method, url, token, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "x-goog-user-project": PROJECT,
    })
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")


def main():
    token = subprocess.run(["gcloud", "auth", "print-access-token"], capture_output=True, text=True, check=True).stdout.strip()
    with urllib.request.urlopen(RULES_URL) as r:
        rules = r.read().decode()
    print("📥 القواعد اتحمّلت (%d سطر)" % rules.count("\n"))

    st, res = call("POST", f"{API}/rulesets", token, {"source": {"files": [{"name": "firestore.rules", "content": rules}]}})
    if st != 200:
        raise SystemExit(f"❌ القواعد اترفضت ({st}): {json.dumps(res, ensure_ascii=False)[:600]}")
    ruleset = res["name"]

    st, res = call("PATCH", f"{API}/releases/cloud.firestore", token, {"release": {"name": RELEASE, "rulesetName": ruleset}})
    if st == 404:
        st, res = call("POST", f"{API}/releases", token, {"name": RELEASE, "rulesetName": ruleset})
    if st != 200:
        raise SystemExit(f"❌ النشر فشل ({st}): {json.dumps(res, ensure_ascii=False)[:600]}")
    print("✅ قواعد الحماية اتنشرت بنجاح على", PROJECT)


main()
