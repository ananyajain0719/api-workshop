# Your First API Call (NewsAPI workshop)

Call a real API from Python in about 20 lines.

## Before the workshop
1. Get a free key at https://newsapi.org (sign up, verify your email, copy the key).
2. Open this repo in a Codespace (green Code button > Codespaces > Create).
3. In the terminal run:

```
pip install -r requirements.txt
export NEWSAPI_KEY="paste_your_key_here"
```

Use your own key. The free plan allows 100 requests per day per key.
Never paste your key into a file or commit it.

The export only lasts for that terminal. If you open a new terminal, run it again.

## Files
- `step1_bare_request.py`: send a request, print the raw response
- `step2_auth.py`: add the API key header
- `step3_parse.py`: parse the JSON and print fields
- `step4_errors.py`: handle errors
- `exercise.py`: your task, fill in the TODOs

Run any file with `python filename.py`.

## Practice APIs
- Open-Meteo (no key): https://open-meteo.com
- GNews: https://gnews.io
- The Guardian Open Platform: https://open-platform.theguardian.com


# Your First API Call (NewsAPI workshop)

Call a real API from Python in about 20 lines.

## Before the workshop

1. Get a free key at https://newsapi.org (sign up, verify your email, copy the key).
2. Open this repo in a Codespace: green **Code** button > **Codespaces** > **Create codespace**.
3. In the terminal at the bottom, run these two lines one at a time:

```
pip install -r requirements.txt
export NEWSAPI_KEY=paste_your_key_here
```

Replace only `paste_your_key_here` with your real key.
Keep `export NEWSAPI_KEY=` exactly as written.

**No spaces anywhere around the `=` sign.** The whole thing is one line.

Right: `export NEWSAPI_KEY=abc123`
Wrong: `export NEWSAPI_KEY = abc123`
Wrong: `export NEWSAPI_KEY= abc123`

4. Check it worked:

```
echo $NEWSAPI_KEY
```

It should print your key. If it prints nothing, repeat step 3.

Use your own key. The free plan allows 100 requests per day per key.
Never paste your key into a file, a chat, or a GitHub commit.
The `export` only lasts for that terminal. If you open a new terminal, run it again.

## Files

- `step1_bare_request.py`: send a request, print the raw response
- `step2_auth.py`: add the API key header
- `step3_parse.py`: parse the JSON and print fields
- `step4_errors.py`: handle errors
- `exercise.py`: your task, fill in the TODOs

Run any file with `python filename.py`.

## Troubleshooting

| What you see | What it means |
|---|---|
| `not a valid identifier` | There is a space around the `=`, or part of the export line is missing. Retype it on one line. |
| `command not found` after pasting the key | The key was split across two lines. Type it by hand. |
| `ModuleNotFoundError: requests` | Run `pip install -r requirements.txt` again. |
| Status code 401 | The key isn't set in this terminal. Run `echo $NEWSAPI_KEY`. |
| Status code 429 | You hit the 100 requests per day limit. |

Step 1 is supposed to print a 401. That's the point of the demo.

## Practice APIs

- Open-Meteo (no key): https://open-meteo.com
- GNews: https://gnews.io
- The Guardian Open Platform: https://open-platform.theguardian.com
