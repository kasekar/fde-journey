# Learning Log

## 2026-11-30
**Q:** What is the difference between `print(f"Hello {name}")` and `print("Hello " + name)`?

**A:** Same output when `name` is a string. An f-string converts any value to text automatically;
`+` does no conversion, so joining a string and a non-string (e.g. an int) raises `TypeError`.
F-strings also allow expressions and formatting inside `{}`.

## 2026-11-30
**Q:** Should I default to f-strings in general?

**A:** Yes, for mixing text and values. Exceptions: `join()` for combining many strings, plain strings
when nothing is inserted, parameterized queries for SQL (never f-strings), and `%s`-style args for logging.

## 2026-11-30
**Q:** How do I build a script that fetches GitHub repos and saves them to CSV, then SQLite (guided, not coded for me)?

**A:** Build and check one stage at a time: fetch JSON -> pick fields into a list of dicts -> write CSV -> write SQLite.
Handle HTTP errors, missing values (`None`), pagination, and re-runs; use `?` or named placeholders for SQL values.

## 2026-11-30
**Q:** Can you run my code and see where I am so far?

**A:** Stage 1 started: `github_repos.py` makes a GET request and prints the response text. Next: use the
user repos URL, add a timeout, and print the status code. The `scratch.py` loop names are fixed.

## 2026-11-30
**Q:** Can you run my updated code and check it again?

**A:** The URL is fixed: the script now gets octocat's repos. Before testing a made-up username, add a
timeout and replace the full text print with the status code.

## 2026-11-30
**Q:** Why did my API call work with no authentication?

**A:** GitHub lets anyone read public data, and this endpoint only returns public repos. Without a login, the
limit is 60 requests/hour per IP. Private data and making changes require authentication (e.g. a token).

## 2026-11-30
**Q:** Can you run my latest code and check it again?

**A:** Got a 404 because the timeout text is inside the URL's quotes, so it's part of the URL. `raise_for_status`
without `()` refers to the method but doesn't call it, so no error was raised. `status_code` holds the number.


## 2026-11-30
**Q:** I fixed my code; can you run it and check it again?

**A:** The timeout fix worked: the request now returns 200. `raise_for_status` still isn't called (no `()`), so
errors would go unnoticed. When called, it returns `None` on success and raises `HTTPError` for 4xx/5xx,
so call it without printing it and print the status code separately. 0.5s is a short timeout.

## 2026-11-30
**Q:** I updated my code again; can you run it and check it?

**A:** `status_code` prints 200 correctly, but the `raise_for_status` line is gone, so nothing stops the script on
a 404. Printing the status only shows it; calling `raise_for_status()` stops on 4xx/5xx. Use both, status first.

## 2026-11-30
**Q:** I added the error check back; can you run my code and check it?

**A:** It prints 200, but `raise_for_status` still has no `()`, so the check never runs. Python allows a method name
alone on a line and silently does nothing with it. Testing only the success case can't reveal this; test a 404 too.

## 2026-11-30
**Q:** I fixed the error check; can you run my code and check it again?

**A:** `raise_for_status()` is now called correctly, and octocat returns 200. Still to do: test a made-up username
(expect `HTTPError`). Next: parse the JSON, then check its type and length before using it.

## 2026-11-30
**Q:** Why don't I see an option to get the content length?

**A:** Length isn't a `requests` option: use Python's built-in `len()`, which takes the object as an argument.
`r.text` is a string, so its length counts characters. Parse the JSON first; then `len()` counts top-level items.

## 2026-11-30
**Q:** Can you look at my code and help me (using `.len()` on `r.text`)?

**A:** `len` is a built-in function, not a string method, so `.len()` raises `AttributeError`. The object goes inside
the parentheses, like with `print` and `int`. `r.text` is still a string; parse the JSON to count repos.

## 2026-11-30
**Q:** Can you check my code? I'm still struggling with length.

**A:** `r.json()` is correct and gives a list of repo dictionaries. `len` works like my own `square` function: pass
it the value in parentheses (no dot), and it returns a number to print. Here, that number is the count of repos
in this response.

## 2026-11-30
**Q:** I got the length working; what's next?

**A:** `len(response_content)` returns 8: the number of repos in this response. Next: get the first repo by index, look
at its keys, and choose 4-5 CSV fields. Then loop to build a smaller dictionary per repo and collect them in a list.

## 2026-11-30
**Q:** I know it won't run, but can you analyze my loop?

**A:** The loop line is right: each `repo` is one dictionary from the list. `repo.name` fails because dots look up
attributes, not dictionary keys. Use square brackets with the key as a string (in quotes) to get its value.

## 2026-11-30
**Q:** Can you analyze my updated loop (using `repo.key['name']`)?

**A:** `['name']` is right, but dictionaries have no `.key` attribute. Square brackets already mean "look up this key",
so they go right after the dictionary variable. `.keys()` lists all keys; it isn't needed to get one value.

## 2026-11-30
**Q:** What was on the docket for today?

**A:** No daily plan is saved here; the log shows the GitHub repos project: fetch JSON -> list of dicts -> CSV -> SQLite.
Fetching works, and the loop prints name and language. Next: build the smaller list. The 404 test isn't recorded yet.

## 2026-12-01
**Q:** In `bank.py`, how do I check if the first character is an h?

**A:** Either get the character at index 0 and compare it with `==`, or use the string method `startswith()`, which
returns `True`/`False`. On an empty string, index 0 raises `IndexError`, but `startswith("h")` returns `False`.

## 2026-12-01
**Q:** What other super useful Python functions are there (like `startswith`)?

**A:** Start with `split`/`join`/`replace`/`isdigit` (strings), `append`/`pop` (lists), `get`/`items` (dicts), `set.add`,
and built-ins `enumerate`, `zip`, `sorted`, `sum`, `min`/`max`, `range`, `any`/`all`. `Counter` and `defaultdict` are
useful imports. `sorted()` returns a new list; `.sort()` changes the list and returns `None`.

## 2026-12-01
**Q:** What is `if __name__ == "__main__":`?

**A:** Python sets `__name__` to `"__main__"` in the file you run, or to the module's name in a file you import. Code
under this check runs only when you run the file directly, so others can import its functions without starting it.

## 2026-12-01
**Q:** Can I do this: `hours, minutes = float(time.split(":"))`?

**A:** No. `split` returns a list, and `float()` converts one string or number, so this raises `TypeError`. Unpack the
two strings first, then convert each one (`map` can also apply `float` to each item).

## 2026-12-01
**Q:** Is there a shortcut for commenting and uncommenting lines?

**A:** In VS Code or PyCharm on Windows, `Ctrl+/` toggles comments on the current line or all selected lines.
In IDLE, `Alt+3` comments and `Alt+4` uncomments.

## 2026-12-01
**Q:** Today's goal: how do I turn the big repo dicts into a list of small ones with only 4-5 fields?

**A:** Create an empty list before the loop. For each repo, build a new dict from looked-up values and append it, then
print the list after the loop. For the owner's login, use two key lookups in a row: one for the owner, one for login.

## 2026-12-01
**Q:** Can you look at my code (picking fields with an inner `.items()` loop)?

**A:** `.items()` gives one (key, value) pair at a time, so it can't fill 4 variables; variable names don't select keys.
Drop the inner loop and look up each key on `repo`. `{}` makes an empty dict, so use `[]` for the results list.
`.copy()` takes no arguments and doesn't add items; use `append` on the list.

## 2026-12-01
**Q:** Something like this (inner `.items()` loop with an `if` to filter keys, then `update(key, value)`)?

**A:** The filter works, but `update` doesn't take a separate key and value; Java's `put` is `d[key] = value`. One shared
dict would also be overwritten by each repo: make a new dict per repo and append it to a list. Since the keys are
known, direct lookups are simpler than looping through every field.

## 2026-12-01
**Q:** I'm really struggling to understand what I need to do here (building the list of small dicts).

**A:** Think of filling out one index card per repo and adding it to a pile: each card is a small dict, the pile is
a list. Start with one repo and no loop: build one small dict and print it. Then move that into the loop and append.

## 2026-12-01
**Q:** Like that? (building `small_repo` from the first repo with four fields)

**A:** Yes, the dict is built correctly with all four lookups; it just isn't printed yet. Next: make the results
variable a list (`[]`), move the dict into the loop in place of the `[0]` line, append it, and print after the loop.

## 2026-12-01
**Q:** Like that? (building and printing `small_repo` inside the loop)

**A:** Yes, the loop makes 8 correct small dicts, but they're only printed, not saved; `small_repo` is replaced each
time. Still to do: change `{}` to `[]`, append each dict inside the loop, and print the list after it.

## 2026-12-01
**Q:** I think I did it? (list of small repo dicts)

**A:** Yes, goal met: `select_fields` is a list of 8 different dicts, each with only the four chosen fields. Pattern:
empty list before the loop, new dict and `append` inside it, print after it. Next: owner login bonus, then CSV.

## 2026-12-01
**Q:** Does the list go before the loop and the dict inside it because of scope?

**A:** Right placement, but not because of scope: Python `for` loops don't create one (unlike Java blocks). It's about
how often each line runs: `[]` once for one list, `{...}` every loop for a new dict. Reusing one dict and appending it
8 times would give 8 references to the same dict, all showing the last repo.

## 2026-12-01
**Q:** How do I do the CSV part?

**A:** Use `csv.DictWriter`: open a file with `with` (write mode, `newline=""`, UTF-8), create the writer with the file
and `fieldnames`, write the header, then the rows. Fieldnames must cover every dict key, or you get `ValueError`.
`None` becomes an empty cell, and `"w"` mode replaces the file on each run.

## 2026-12-01
**Q:** I think I did it? (writing the repos to a CSV)

**A:** Yes: `repos.csv` has 1 header and 8 repo rows, `None` became empty cells, and a rerun replaced the file. Still to
add: `encoding="utf-8"`. Optional: `writerows` can replace the `writerow` loop. Next: SQLite.

## 2026-12-01
**Q:** Can you check my CSV code again?

**A:** `encoding="utf-8"` is added correctly, and `repos.csv` still has 1 header and 8 repo rows. The CSV stage is done.
Next: choose SQLite column types and a unique key so reruns don't create duplicates.

## 2026-12-03
**Q:** Check my github_repos.py work (try/except + SQLite stage).

**A:** try/except/else and the named-placeholder INSERT are correct, but `repos.db` has 0 rows: inserts sit in an open
transaction until `commit()`, and the connection is never closed. Still open: reruns will duplicate rows (no unique key).

## 2026-12-03
**Q:** Check now (after adding commit/close).

**A:** Works: `repos.db` now has 8 rows. `con.commit()` is indented inside the loop, so it saves once per row instead
of once at the end. Still open: no unique key, so a rerun gives 16 rows. Changing `CREATE TABLE IF NOT EXISTS` won't alter the existing table; delete `repos.db` first.

## 2026-12-03
**Q:** How do I commit and push?

**A:** `git status` → `git add <files>` (stage) → `git commit -m "message"` (save locally) → `git push` (send to GitHub).
This branch already tracks origin, so a plain `git push` works. Don't commit generated files like `repos.db`; add them to `.gitignore`.

## 2026-12-03
**Q:** Commit and push everything.

**A:** Committed all 7 changed/new files as `a8ae763` on `python-basics-and-github-repos` and pushed to origin.
`repos.db` went in too; to stop tracking it: `git rm --cached` + add `*.db` to `.gitignore`.

## 2026-12-03
**Q:** Add repos.db to .gitignore.

**A:** Added `*.db` to `.gitignore` and ran `git rm --cached` on `repos.db`. `.gitignore` only affects untracked files,
so an already-committed file must be untracked too. The local file stays; the removal reaches GitHub on the next commit + push.

## 2026-12-03
**Q:** Also ignore .csv.

**A:** Added `*.csv` to `.gitignore` and ran `git rm --cached` on `repos.csv` (local file kept). Note `*.csv` ignores every
CSV in the repo; use `repos.csv` instead to ignore only that one.

## 2026-12-03
**Q:** Push (the .gitignore changes).

**A:** Committed `.gitignore`, the untracking of `repos.db`/`repos.csv`, and the log, then pushed. The generated data
files are now gone from GitHub but remain on disk and stay ignored.
