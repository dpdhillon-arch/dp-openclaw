import os
import argparse
import requests

try:
    from dotenv import load_dotenv
except ImportError:
    print("You need to install python-dotenv: pip install python-dotenv")
    exit(1)

# Load API key from .env
load_dotenv(dotenv_path='../.env')
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")

parser = argparse.ArgumentParser()
parser.add_argument('-q', '--query', required=True)
args = parser.parse_args()

if not TAVILY_API_KEY:
    print("TAVILY_API_KEY not found in .env!")
    exit(1)

url = "https://api.tavily.com/search"
headers = {"Authorization": f"Bearer {TAVILY_API_KEY}", "Content-Type": "application/json"}
data = {"query": args.query, "max_results": 5}

try:
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    results = response.json()
except Exception as e:
    print(f"Error calling Tavily API: {e}")
    exit(1)

print(f"Query: {args.query}")
print(f"\nTop results from Tavily:\n")

if "results" in results:
    for idx, item in enumerate(results["results"]):
        # Adjust keys per actual Tavily response format if needed
        title = item.get("title", "")
        snippet = item.get("snippet", "")
        source = item.get("url", "")
        print(f"{idx + 1}. {title}\n   {snippet}\n   Source: {source}\n")
else:
    print(results)

