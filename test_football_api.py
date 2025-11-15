import requests
import json

# URL of your running API
url = "http://127.0.0.1:8000/predict_football"

# Example payload
payload = {
    "home_team": "TeamA",
    "away_team": "TeamB",
    "home_team_stats": {
        "goals_scored": 12,
        "goals_conceded": 5,
        "wins": 4,
        "draws": 2,
        "losses": 1
    },
    "away_team_stats": {
        "goals_scored": 8,
        "goals_conceded": 6,
        "wins": 3,
        "draws": 1,
        "losses": 3
    },
    "recent_form": {
        "home_team_last_5": ["W", "D", "W", "L", "W"],
        "away_team_last_5": ["L", "W", "D", "L", "W"]
    }
}

# Send POST request
response = requests.post(url, json=payload)

# Print the response
print("Status Code:", response.status_code)
print("Response JSON:", response.json())
