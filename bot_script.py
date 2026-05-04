import os
import json
import requests

def run_bot():
    # 1. Get the "context" of the event (who commented and what they said)
    event_path = os.getenv("GITHUB_EVENT_PATH")
    with open(event_path, 'r') as f:
        event_data = json.load(f)

    # Extract the comment text and the URL to post a reply
    user_message = event_data['comment']['body']
    comments_url = event_data['issue']['comments_url']
    
    # 2. Ask the AI for a response
    ai_key = os.getenv("AI_API_KEY")
    ai_url = f"https://googleapis.com{ai_key}"
    
    payload = {"contents": [{"parts": [{"text": user_message}]}]}
    ai_response = requests.post(ai_url, json=payload)
    bot_text = ai_response.json()['candidates'][0]['content']['parts'][0]['text']

    # 3. Post the AI response back to the GitHub Issue
    github_token = os.getenv("GITHUB_TOKEN")
    headers = {
        "Authorization": f"token {github_token}",
        "Accept": "application/vnd.github.v3+json"
    }
    msg_data = {"body": bot_text}
    requests.post(comments_url, headers=headers, json=msg_data)

if __name__ == "__main__":
    run_bot()
