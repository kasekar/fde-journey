import requests
import csv
import sqlite3

try:
    r = requests.get('https://api.github.com/users/octocat/repos', timeout = 30)
    r.raise_for_status()
except requests.RequestException as e:
    print(e)
else:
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

    con = sqlite3.connect("repos.db")
    cur = con.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS repos (name TEXT PRIMARY KEY, language TEXT, stargazers_count INTEGER, updated_at TEXT)")
    for repo in select_fields:
        cur.execute("INSERT or REPLACE INTO repos VALUES (:name, :language, :stargazers_count, :updated_at)",repo)
    con.commit()        
    con.close()