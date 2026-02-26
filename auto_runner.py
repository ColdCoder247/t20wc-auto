
import json
import os
from match_fetcher import fetch_match, extract_score
from generate_preview import generate_preview
from generate_result import generate_result
from telegram_post import send_telegram
from facebook_post import post_facebook

STATE_FILE = "state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def main():
    state = load_state()
    match = fetch_match()

    if not match:
        print("No match found")
        return

    match_id = match["id"]
    status = match["status"].lower()
    teamA_score, teamB_score = extract_score(match)

    old_status = state.get("last_status")
    old_score = state.get("last_score", {})

    # Result detection
    if status == "completed" and old_status != "completed":
        image_path, caption = generate_result()
        send_telegram(image_path, caption)
        post_facebook(image_path, caption)
        state.update({
            "last_match_id": match_id,
            "last_status": status,
            "last_score": {"teamA": teamA_score, "teamB": teamB_score},
            "last_post_type": "result"
        })
        save_state(state)
        return

    # Match started
    if status == "live" and old_status != "live":
        image_path, caption = generate_preview()
        send_telegram(image_path, caption)
        post_facebook(image_path, caption)
        state.update({
            "last_match_id": match_id,
            "last_status": status,
            "last_score": {"teamA": teamA_score, "teamB": teamB_score},
            "last_post_type": "start"
        })
        save_state(state)
        return

    print("No significant update")

if __name__ == "__main__":
    main()
