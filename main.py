import os
import requests
from flask import Flask, request
from threading import Thread
import time
import datetime

BOT_ID = "c878a717127a4e5001b7b131b7"

app = Flask(__name__)

def send(msg):
    requests.post("https://api.groupme.com/v3/bots/post", json={"bot_id": BOT_ID, "text": msg})

def nhl(url):
    return requests.get("https://statsapi.web.nhl.com/api/v1/" + url).json()

def team_id(name):
    name = name.lower()
    teams = nhl("teams")["teams"]
    for t in teams:
        if name in t["name"].lower() or name in t["teamName"].lower() or name in t["abbreviation"].lower() or name in t["locationName"].lower():
            return t["id"]
    for t in teams:
        if t["name"] == "Montreal Canadiens":
            return t["id"]

def today_schedule():
    d = datetime.date.today().strftime("%Y-%m-%d")
    data = nhl("schedule?date=" + d)
    games = data.get("dates", [])
    if not games:
        return "no games today"
    out = []
    for g in games[0]["games"]:
        h = g["teams"]["home"]["team"]["name"]
        a = g["teams"]["away"]["team"]["name"]
        t = g["gameDate"][11:16]
        out.append(a + " at " + h + " " + t)
    return "\n".join(out)

def last_game(tid):
    data = nhl(f"teams/{tid}?expand=team.schedule.previous")
    g = data["teams"][0]["previousGameSchedule"]["dates"][0]["games"][0]
    h = g["teams"]["home"]
    a = g["teams"]["away"]
    return f"{a['team']['name']} {a['score']} at {h['team']['name']} {h['score']}"

def next_game(tid):
    data = nhl(f"teams/{tid}?expand=team.schedule.next")
    g = data["teams"][0]["nextGameSchedule"]["dates"][0]["games"][0]
    h = g["teams"]["home"]["team"]["name"]
    a = g["teams"]["away"]["team"]["name"]
    t = g["gameDate"][11:16]
    return f"{a} at {h} {t}"

def player_stats(name):
    data = nhl("people?names=" + name)
    if "people" not in data or not data["people"]:
        return "not found"
    pid = data["people"][0]["id"]
    s = nhl(f"people/{pid}/stats?stats=statsSingleSeason")
    st = s["stats"][0]["splits"]
    if not st:
        return "no stats"
    st = st[0]["stat"]
    return f"{name}: {st['goals']}g {st['assists']}a {st['points']}pts"

def compare_players(a, b):
    return player_stats(a) + "\n" + player_stats(b)

def compare_teams(a, b):
    ta = team_id(a)
    tb = team_id(b)
    sa = nhl(f"teams/{ta}/stats")["stats"][0]["splits"][0]["stat"]
    sb = nhl(f"teams/{tb}/stats")["stats"][0]["splits"][0]["stat"]
    return f"{a}: {sa['goalsPerGame']} gpg, {sa['goalsAgainstPerGame']} gapg\n{b}: {sb['goalsPerGame']} gpg, {sb['goalsAgainstPerGame']} gapg"

def injuries(tid):
    data = nhl("injuries")
    out = []
    for i in data.get("injuries", []):
        if i["team"]["id"] == tid:
            out.append(i["player"]["fullName"] + " " + i["description"])
    return "\n".join(out) if out else "no injuries"

def depth(tid):
    d = nhl(f"teams/{tid}?expand=team.roster")
    r = d["teams"][0]["roster"]["roster"]
    out = [p["person"]["fullName"] for p in r]
    return "\n".join(out)

def faceoffs(tid):
    s = nhl(f"teams/{tid}/stats")["stats"][0]["splits"][0]["stat"]
    return f"fo% {s['faceOffWinPercentage']}"

def special(tid):
    s = nhl(f"teams/{tid}/stats")["stats"][0]["splits"][0]["stat"]
    return f"pp {s['powerPlayPercentage']} pk {s['penaltyKillPercentage']}"

def goal_alerts():
    last = {}
    while True:
        d = datetime.date.today().strftime("%Y-%m-%d")
==> Deploying...
==> Setting WEB_CONCURRENCY=1 by default, based on available CPUs in the instance
==> Running 'python main.py'
==> Application exited early
==> Common ways to troubleshoot your deploy: https://render.com/docs/troubleshooting-deploys
==> Running 'python main.py'
