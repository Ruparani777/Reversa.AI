import requests, time, webbrowser

API_URL = "http://localhost:8000/submit_idea"
DASHBOARD_URL = "http://localhost:8501"

def submit_demo_ideas():
    ideas = [
        {"title": "AI Chrome Extension", "context": {"trend": "developer tools"}},
        {"title": "No-Code Analytics Tool", "context": {"trend": "SaaS automation"}},
        {"title": "AI Meeting Summarizer", "context": {"trend": "productivity"}}
    ]
    for idea in ideas:
        print(f"Submitting idea: {idea['title']}")
        try:
            resp = requests.post(API_URL, json=idea)
            if resp.ok:
                data = resp.json()
                print(f"Score: {data.get('score'):.2f}, Accepted: {data.get('accepted')}")
            else:
                print(f"Error: {resp.text}")
        except Exception as e:
            print(f"Exception: {e}")
        time.sleep(1)

def main():
    webbrowser.open(DASHBOARD_URL)
    time.sleep(5)
    submit_demo_ideas()
    print("✅ Demo complete. Check dashboard for live results.")

if __name__ == "__main__":
    main()


6️⃣ Docker & Terraform
