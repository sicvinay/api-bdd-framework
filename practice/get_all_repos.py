import requests

url = "https://api.github.com/users/sicvinay/repos"

all_repos = []

while url:
    response = requests.get(url, timeout=10)

    assert response.status_code == 200

    data = response.json()

    all_repos.extend(data)

    url = response.links.get("next", {}).get("url")

st = set()

for repo in all_repos:
    st.add(repo["id"])



assert len(all_repos) == len(st), "Duplicate repository IDs found"

print("Total repositories:", len(all_repos))
print("Duplicate validation passed")