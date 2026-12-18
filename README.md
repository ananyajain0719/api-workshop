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
