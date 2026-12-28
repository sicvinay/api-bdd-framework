import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = "https://api.github.com/repos/sicvinay/api-automation-sandbox/issues"

token = os.getenv("GITHUB_TOKEN")
assert token, "GitHub token is missing"
payload = {
    "title": "API Automation Test Issue",
    "body": "This issue was created using Python Requests."
}
headers = {"Authorization" : f"Bearer {token}"}
response = requests.post(url, headers=headers,timeout=10, json=payload)

assert response.status_code == 201
data = response.json()
print("Issue number:", data["number"])
print("Issue title:", data["title"])
print("Issue state:", data["state"])
assert data["title"] == payload["title"]

print("Created issue number:", data["number"])
print(response.status_code)

issue_number = data["number"]
get_url = f"{url}/{issue_number}"
response1 = requests.get(get_url, timeout=10, headers=headers)
assert response1.status_code == 200
json_response1 = response1.json()
assert payload["title"] == json_response1["title"]
assert json_response1["body"] == payload["body"]
assert data["number"] == json_response1["number"]
print("validation completed")

payload1 = {
    "title" : "Updated API Automation Test"
}

response2 = requests.patch(get_url,headers=headers,timeout=10,json=payload1)
assert response2.status_code == 200
data2 = response2.json()
assert data2["title"] == payload1["title"]

response3 = requests.get(get_url, headers=headers, timeout=10)
assert response3.status_code == 200
data3 = response3.json()

assert data3["title"] == payload1["title"], (
    f"Title mismatch: Expected {payload1['title']}, "
    f"but received {data3['title']}"
)
assert data3["body"] == data["body"]
assert data3["number"] == data["number"]
print(data3["title"])
print("title update completed")

payload2 = {
    "state" : "closed"
}

response4 = requests.patch(get_url,timeout=10,headers=headers,json=payload2)
assert response4.status_code == 200
data4 = response4.json()
assert data4["state"] == payload2["state"]

response5= requests.get(get_url,headers=headers,timeout=10)
assert response5.status_code == 200
data5 = response5.json()
assert data5["state"] == payload2["state"]
assert data5["number"] == data["number"]
assert data5["title"] == data2["title"]
assert data5["body"] == data["body"]
print("state of the issue is :" + data5["state"])

ls = [{"k":1,"j":2},{"l":3,"m":4}]
ls2=[1,2]
print(len(ls))
print(len(ls2))

