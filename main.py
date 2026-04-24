import requests
import json

class AutoTargeter:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://api.autotargeter.io/v1/segment"

    def get_target(self, user_profile):
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        try:
            response = requests.post(self.url, json=user_profile, headers=headers, timeout=5)
            response.raise_for_status()
            return response.json().get("segment_id")
        except requests.exceptions.RequestException as e:
            return f"Error: {e}"

# Usage example
client = AutoTargeter("sk_live_51abc123")
user = {"email": "test@dev.com", "behavior": "high_churn_risk", "spend": 150}
print(f"Target Segment: {client.get_target(user)}")