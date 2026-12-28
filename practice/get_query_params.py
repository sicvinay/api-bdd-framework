import requests

url = "https://api.github.com/users/sicvinay/repos"

params = {
    "per_page": 5,
    "sort": "created",
    "direction": "desc"
}

response = requests.get(url, params=params, timeout=10)

print(response.url)
print(response.status_code)
print(response.json())

print("###############################################################################")

data = response.json()

print(type(data))
print(len(data))
print(type(data[0]))
print(data[0]["id"])

print("###############################################################################")

ls = []
for repo in data:
    ls.append(repo["name"])
    print(repo["name"])
    print(repo["private"])
    print(repo["created_at"])

print("###############################################################################")

assert response.status_code == 200
assert isinstance(data, list)
assert len(data) <= 5

for repo in data:
    assert "name" in repo
    assert repo["private"] is False

print("All validations passed")

print("###############################################################################")

created_dates = []

for repo in data:
    created_dates.append(repo["created_at"])


print(created_dates)

assert created_dates == sorted(created_dates, reverse = True)

print("Sorting validation passed")
