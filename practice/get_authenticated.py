import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

assert token, "GitHub token is missing"

url = "https://api.github.com/user"

headers = {
    "Authorization": f"Bearer {token}"
}

response = requests.get(url, headers=headers, timeout=10)

assert response.status_code == 200

data = response.json()

print("Authenticated user:", data["login"])
print("Authentication successful")