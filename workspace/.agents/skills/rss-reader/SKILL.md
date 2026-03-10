---
name: rss-reader
description: RSS/Atom feed reader for financial news. Fetch and parse RSS feeds from Financial Times, Barron's, and other sources using curl and xmllint.
metadata: {"openclaw":{"requires":{}}}
---

# RSS Feed Reader

Read and parse RSS/Atom feeds from financial news sources using `curl` and `xmllint`.

## Available Financial News Feeds

### Financial Times
| Feed | URL |
|------|-----|
| Markets | `https://www.ft.com/markets?format=rss` |
| Companies | `https://www.ft.com/companies?format=rss` |
| World News | `https://www.ft.com/world?format=rss` |
| Opinion | `https://www.ft.com/opinion?format=rss` |
| Technology | `https://www.ft.com/technology?format=rss` |
| Climate Capital | `https://www.ft.com/climate-capital?format=rss` |
| US Economy | `https://www.ft.com/us-economy?format=rss` |
| China | `https://www.ft.com/world/asia-pacific/china?format=rss` |

**FT Pattern:** Any FT section can be turned into an RSS feed by appending `?format=rss` to the section URL.

### Barron's
| Feed | URL |
|------|-----|
| Market Data Center | `https://www.barrons.com/xml/rss/3_7510.xml` |

### Bloomberg (Public — limited)
Bloomberg does not offer public RSS feeds. Use the `apify` skill with Bloomberg scrapers for Bloomberg news content.

## How to Fetch and Parse RSS Feeds

### Fetch raw XML
```bash
curl -sL "https://www.ft.com/markets?format=rss"
```

### Extract article titles
```bash
curl -sL "https://www.ft.com/markets?format=rss" | xmllint --xpath '//item/title/text()' - 2>/dev/null
```

### Extract titles and links together
```bash
curl -sL "https://www.ft.com/markets?format=rss" | xmllint --format - 2>/dev/null | grep -E '<title>|<link>' | head -40
```

### Extract structured data (title, link, pubDate) per item
```bash
curl -sL "FEED_URL" | xmllint --format - 2>/dev/null | awk '
/<item>/ {item=1; title=""; link=""; date=""}
/<\/item>/ {if(item) print date " | " title " | " link; item=0}
item && /<title>/ {gsub(/.*<title>|<\/title>.*/, ""); title=$0}
item && /<link>/ {gsub(/.*<link>|<\/link>.*/, ""); link=$0}
item && /<pubDate>/ {gsub(/.*<pubDate>|<\/pubDate>.*/, ""); date=$0}
'
```

### Get latest N headlines from a feed
```bash
curl -sL "FEED_URL" | xmllint --format - 2>/dev/null | awk '
/<item>/ {item=1; count++; title=""; link=""}
/<\/item>/ {if(item) print count ". " title "\n   " link "\n"; item=0}
item && /<title>/ {gsub(/.*<title>|<\/title>.*/, ""); title=$0}
item && /<link>/ {gsub(/.*<link>|<\/link>.*/, ""); link=$0}
' | head -30
```

### Fetch a specific article's content
After getting article URLs from RSS, use `curl` to fetch the full page:
```bash
curl -sL "ARTICLE_URL" | xmllint --html --xpath '//article' - 2>/dev/null
```

## Multiple Feeds at Once
To scan multiple feeds quickly:
```bash
for feed in "https://www.ft.com/markets?format=rss" "https://www.ft.com/companies?format=rss" "https://www.ft.com/world?format=rss"; do
  echo "=== $feed ==="
  curl -sL "$feed" | xmllint --format - 2>/dev/null | awk '
  /<item>/ {item=1; count++; title=""}
  /<\/item>/ {if(item && count<=5) print "  " count ". " title; item=0}
  item && /<title>/ {gsub(/.*<title>|<\/title>.*/, ""); title=$0}
  '
done
```

## Tips
- FT RSS feeds include article summaries but not full text (paywall). Use the link to read the full article if the user has a subscription.
- Barron's RSS is limited. For more Barron's content, check the AgentMail inbox for Barron's newsletters.
- Always include the publication date when presenting RSS results to the user.
- If `xmllint` is not available, fall back to `grep` and `sed` for basic XML parsing.
- RSS feeds typically update every 15-30 minutes.

## Newsletter Integration
FT and Barron's newsletters are delivered to the AgentMail inbox at `dhillon_research@agentmail.to`. Use the `agentmail` skill to read and process newsletter content. Newsletters provide richer content than RSS feeds, including analysis and commentary.
