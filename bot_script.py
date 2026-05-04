import os
import requests

def get_ai_response(user_text):
    # This example uses a generic structure for an AI API call
    api_key = os.getenv("AI_API_KEY")
    url = "https://googleapis.com"
    
    payload = {"contents": [{"parts": [{"text": user_text}]}]}
    response = requests.post(f"{url}?key={api_key}", json=payload)
    
    return response.json()['candidates'][0]['content']['parts'][0]['text']

def post_to_github(reply_text):
    token = os.getenv("GITHUB_TOKEN")
    # GitHub provides the event path which contains the issue details
    # In a real bot, you'd parse this to get the specific 'comments_url'
    print(f"AI says: {reply_text}")

if __name__ == "__main__":
    # In a real action, you'd pull the latest comment from the GitHub Event JSON
    test_input = "Explain GitHub Actions like I'm five."
    ai_reply = get_ai_response(test_input)
    post_to_github(ai_reply)
