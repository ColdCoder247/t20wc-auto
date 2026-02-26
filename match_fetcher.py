
import requests
import os

API_KEY = os.getenv("CRICKET_API_KEY")
SERIES = "T20 World Cup"

def fetch_match():
    url = f"https://api.cricketdata.org/v1/matches?apikey={API_KEY}"
    data = requests.get(url).json().get("data", [])
    for match in data:
        if SERIES.lower() in match.get("series","").lower():
            return match
    return None

def extract_score(match):
    score_data = match.get("score", [])

    teamA = {"runs":0,"wickets":0,"overs":0.0}
    teamB = {"runs":0,"wickets":0,"overs":0.0}

    if len(score_data) > 0:
        teamA = {
            "runs": score_data[0].get("r",0),
            "wickets": score_data[0].get("w",0),
            "overs": float(score_data[0].get("o",0))
        }

    if len(score_data) > 1:
        teamB = {
            "runs": score_data[1].get("r",0),
            "wickets": score_data[1].get("w",0),
            "overs": float(score_data[1].get("o",0))
        }

    return teamA, teamB
