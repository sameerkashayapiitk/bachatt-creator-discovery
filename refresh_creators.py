"""
Refresh creators.json from the live Creator Marketplace API, then (optionally) push.

Run from anywhere:
    python refresh_creators.py            # just rewrite creators.json
    python refresh_creators.py --push     # rewrite + git commit + git push (site updates in ~1 min)

Reads the Page/User token from ../.env (the 'creator discovery' folder).
After App Review grants Advanced Access, this same script pulls REAL creator data
and the dashboard's mock banner disappears automatically.
"""
import json, re, os, sys, subprocess, urllib.request, urllib.parse, urllib.error
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ENV  = os.path.join(HERE, "..", ".env")
OUT  = os.path.join(HERE, "creators.json")
TOK  = re.search(r"(EAA[A-Za-z0-9]+)", open(ENV, encoding="utf-8").read()).group(1)

LANG = {"bachattapp_telugu":"Telugu","bachattapp_marathii":"Marathi","bachattapp_tamil":"Tamil",
        "bachattapp_kannada":"Kannada","buchutt_global":"Hindi / Global","bachattapp_bengali":"Bengali",
        "bachattapp":"English / Hindi","buchatt_golbal":"Hindi","wealthy_bano12":"Hindi"}

def g(path, params=None, token=None):
    params = params or {}; params["access_token"] = token or TOK
    url = "https://graph.facebook.com/v21.0/" + path + "?" + urllib.parse.urlencode(params)
    try:
        return json.load(urllib.request.urlopen(url, timeout=30))
    except urllib.error.HTTPError as e:
        return {"_err": e.code, "body": json.loads(e.read().decode())}

acc = g("me/accounts", {"fields": "id,name,access_token,instagram_business_account{id,username,followers_count}", "limit": 100})
if "_err" in acc or not acc.get("data"):
    msg = acc.get("body", {}).get("error", {}).get("message", "no pages returned")
    sys.exit(f"ABORT: token invalid/expired or no pages ({msg}). creators.json left unchanged. "
             f"Generate a fresh Page token into ../.env and retry.")
brands = []
for p in acc.get("data", []):
    iba = p.get("instagram_business_account") or {}
    ig = iba.get("id")
    if not ig or not p.get("access_token"):
        continue
    r = g(f"{ig}/creator_marketplace_creators",
          {"limit": 50, "fields": "id,username,name,follower_count,is_verified"}, token=p["access_token"])
    onboarded = "_err" not in r
    creators, mock = [], False
    if onboarded:
        for c in r.get("data", []):
            if str(c.get("username", "")).startswith("mocked_"):
                mock = True
            creators.append({"id": c.get("id"), "username": c.get("username"), "name": c.get("name"),
                             "follower_count": c.get("follower_count"), "is_verified": c.get("is_verified")})
    brands.append({"brand": iba.get("username"), "ig_id": ig, "language": LANG.get(iba.get("username"), "—"),
                   "brand_followers": iba.get("followers_count"), "onboarded": onboarded,
                   "mock": mock, "creator_count": len(creators), "creators": creators})

if sum(b["onboarded"] for b in brands) == 0:
    sys.exit("ABORT: 0 onboarded brands returned — refusing to overwrite creators.json with empty data.")

any_mock = any(b["mock"] for b in brands)
note = ("Standard Access returns Meta mock creators; real usernames, follower counts and insights "
        "unlock with Advanced Access (App Review).") if any_mock else \
       "Live creator data from the Instagram Creator Marketplace API."
out = {"generated_at": date.today().isoformat(),
       "source": "GET /{ig-user-id}/creator_marketplace_creators", "note": note, "brands": brands}
open(OUT, "w", encoding="utf-8").write(json.dumps(out, indent=1, ensure_ascii=False))

print(f"creators.json written · brands={len(brands)} onboarded={sum(b['onboarded'] for b in brands)} "
      f"creators={sum(b['creator_count'] for b in brands)} mock={any_mock}")

if "--push" in sys.argv:
    subprocess.run(["git", "-C", HERE, "add", "creators.json"], check=True)
    subprocess.run(["git", "-C", HERE, "-c", "user.email=frame.video@bachatt.app", "-c", "user.name=Sameer",
                    "commit", "-m", "refresh creators.json"], check=True)
    subprocess.run(["git", "-C", HERE, "push", "origin", "main"], check=True)
    print("git pushed (GitHub Pages backup updates in ~1 min)")

if "--push" in sys.argv or "--deploy" in sys.argv:
    # Deploy to Netlify (folder is linked via .netlify/state.json)
    subprocess.run(["netlify", "deploy", "--prod", "--dir", HERE], cwd=HERE, shell=True)
    print("netlify deployed — https://bachatt-creator-discovery.netlify.app")
