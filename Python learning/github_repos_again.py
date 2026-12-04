import requests
import csv
import sqlite3

try:
    response = requests.get("https://api.github.com/users/octocat/repos", timeout = 200)
    response.raise_for_status()
except requests.RequestException as e:
    print(e)
else:
    final_repo = []
    response_json = response.json()
    for repo in response_json:
        small_repo = {
            "name": repo["name"],
            "language": repo["language"],
            "stargazers_count": repo["stargazers_count"],
            "updated_at": repo["updated_at"]
        }
        final_repo.append(small_repo)

    with open("repos2.csv", "w", newline='') as file:
        fieldnames = ["name", "language", "stargazers_count", "updated_at"]
        writer = csv.DictWriter(file, fieldnames = fieldnames)
        writer.writeheader()
        for row in final_repo:
            writer.writerow(row)

    con = sqlite3.connect("repos2.db")
    cur = con.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS repo2 (name TEXT PRIMARY KEY, language TEXT, stargazers_count INTEGER, updated_at TEXT)")
    for repo in final_repo:
        cur.execute("INSERT OR REPLACE INTO repo2 VALUES (:name, :language, :stargazers_count, :updated_at)", repo)
    con.commit()
    con.close()