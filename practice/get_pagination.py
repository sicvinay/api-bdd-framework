import requests

url = "https://api.github.com/users/sicvinay/repos"

params = {
    "per_page": 5,
    "page": 2
}

response = requests.get(url, params=params, timeout=10)

data = response.json()

print(response.url)
print(response.status_code)
print(len(data))
print(response.headers.get("Link"))

for repo in data:
    print(repo["name"])

print("#############################################################################")

# print(response.headers.get("Link"))
print(response.links)
print(type(response.links))

next_url = response.links.get("next", {}).get("url")

print(next_url)
