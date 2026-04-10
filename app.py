# app.py
#jira
from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

JIRA_URL = "https://heraldcollege-team-l5cg7.atlassian.net"
EMAIL = os.environ["JIRA_EMAIL"]
TOKEN = os.environ["JIRA_TOKEN"]


@app.route("/search", methods=["POST"])
def search():
    jql = request.json.get("jql", "project = KTMBT ORDER BY created DESC")

    # New endpoint — must specify fields explicitly
    r = requests.get(
        f"{JIRA_URL}/rest/api/3/search/jql",
        params={
            "jql": jql,
            "maxResults": 10,
            "fields": "summary,status"
        },
        auth=(EMAIL, TOKEN)
    )

    data = r.json()
    print("JIRA RAW RESPONSE:", data)

    if r.status_code != 200:
        return jsonify({"error": data}), r.status_code

    issues = []
    for i in data.get("issues", []):
        fields = i.get("fields", {})
        issue_id = i.get("id", "unknown")

        # Build issue key from project + id, or use the key if available
        key = i.get("key", issue_id)

        issues.append({
            "key": key,
            "summary": fields.get("summary", "No summary"),
            "status": fields.get("status", {}).get("name", "Unknown")
        })

    return jsonify(issues)


if __name__ == "__main__":
    app.run(port=3000, debug=True)