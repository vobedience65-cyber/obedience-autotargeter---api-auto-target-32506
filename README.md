# autotargeter - API auto-target publicités ou emails

High-performance Python wrapper for the autotargeter API to automate ad and email audience segmentation.

# Automated Audience Targeting via API

Manual audience segmentation is a bottleneck for scaling ad spend and email outreach. `autotargeter` solves this by programmatically mapping user behavioral data to specific targeting vectors using a scoring API. 

### Technical Workflow
The system operates on a vector-matching principle. Instead of static rules, it analyzes input attributes (e.g., LTV, last login, industry) and returns a target-bucket ID compatible with Meta Ads, Google Ads, or ESPs (Email Service Providers).

### Implementation
To integrate the API, you need an endpoint key and a structured JSON payload of your user data. The Python client handles the request and returns the optimal segment.

```python
import requests

TARGET_API = "https://api.autotargeter.io/v1/score"
API_KEY = "your_api_key"

user_data = {
    "user_id": "user_123",
    "metrics": {
        "session_duration": 450, 
        "conversion_rate": 0.02,
        "industry": "SaaS"
    }
}

response = requests.post(TARGET_API, json=user_data, headers={"X-API-KEY": API_KEY})
segment = response.json().get("target_segment")
print(f"Targeting User 123 to: {segment}")
```

### Key Advantages
1. **Dynamic Re-segmentation**: Users move between buckets in real-time based on API responses.
2. **Reduced CPA**: By eliminating low-probability leads from high-cost ad sets.
3. **Cross-Channel Sync**: Same targeting logic applied to both Meta Ads and Klaviyo/Mailchimp campaigns.

### Complexity Analysis
The API operates in $O(1)$ time complexity for lookups, ensuring that high-volume email triggers are not delayed by processing overhead. The backend utilizes a weighted decision tree to categorize users into predefined high-intent or low-intent clusters.