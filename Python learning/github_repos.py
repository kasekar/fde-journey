import requests
import csv

r = requests.get('https://api.github.com/users/octocat/repos', timeout = 30)
r.raise_for_status()

response_content = r.json()
print(len(response_content))
print(r.headers['Content-Type'])
print(r.status_code)

select_fields = []

for repo in response_content:
    small_repo = {
        "name": repo["name"],
        "language": repo["language"],
        "stargazers_count": repo["stargazers_count"],
        "updated_at": repo["updated_at"]
    }
    select_fields.append(small_repo)

with open('repos.csv', 'w', newline='', encoding="utf-8") as csvfile:
    fieldnames = ["name", "language", "stargazers_count", "updated_at"]
    writer=csv.DictWriter(csvfile, fieldnames = fieldnames)

    writer.writeheader()
    for row in select_fields:
        writer.writerow(row)
print(select_fields)