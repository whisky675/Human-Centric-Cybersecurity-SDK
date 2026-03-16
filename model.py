import json
import csv
from datetime import datetime

PROFILE_FILE = "user_profile.json"
LOG_FILE = "behavior_log.csv"


def load_profile():
    try:
        with open(PROFILE_FILE, "r") as f:
            return json.load(f)
    except:
        return {
            "avg_typing_time": 6,
            "avg_clicks": 1,
            "avg_amount": 2000
        }


def save_profile(profile):
    with open(PROFILE_FILE, "w") as f:
        json.dump(profile, f)


import os

def log_behavior(row):

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "time",
                "typing_time",
                "clicks",
                "amount",
                "changes",
                "new_payee",
                "deviation",
                "risk_score"
            ])

        writer.writerow(row)


def predict_risk(typing_time, clicks, amount, changes, new_payee):

    profile = load_profile()

    avg_time = profile["avg_typing_time"]
    avg_clicks = profile["avg_clicks"]
    avg_amount = profile.get("avg_amount", 2000)

    risk_score = 0
    signals = []

    # Behaviour deviation
    deviation = abs(typing_time - avg_time) / avg_time

    if deviation > 0.5:
        risk_score += 2
        signals.append("Behaviour deviation")

    # Panic clicking
    if clicks > avg_clicks + 1:
        risk_score += 1
        signals.append("Rapid clicking")

    # Large payment
    if amount > avg_amount * 10:
        risk_score += 2
        signals.append("Unusually large payment")

    # Rushed transaction
    if typing_time < 2:
        risk_score += 2
        signals.append("Rushed payment")

    # Frequent changes
    if changes > 2:
        risk_score += 1
        signals.append("Repeated input changes")

    # New payee
    if new_payee:
        risk_score += 1
        signals.append("New payee")

    # Update baseline slowly
    profile["avg_typing_time"] = (avg_time + typing_time) / 2
    profile["avg_clicks"] = (avg_clicks + clicks) / 2
    profile["avg_amount"] = (avg_amount + amount) / 2

    save_profile(profile)

    # Log data
    log_behavior([
        datetime.now().strftime("%H:%M:%S"),
        typing_time,
        clicks,
        amount,
        changes,
        new_payee,
        deviation,
        risk_score
    ])

    return risk_score, deviation, signals