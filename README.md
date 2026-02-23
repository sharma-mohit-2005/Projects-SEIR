# 🕷️ Web Crawler & SimHash Similarity Checker

A Python-based web crawler that extracts content from web pages and computes **SimHash** to measure similarity between two URLs.

---

## 📁 Project Structure

```
crawler/
├── new_crawler.py        # Web crawler — fetches title, body, links
├── simhash_compare.py    # SimHash — compares two URLs for similarity
└── README.md
```

---

## 🔧 Requirements

```bash
pip install requests beautifulsoup4
```

---

## 🚀 How to Run

### 1. Web Crawler
```bash
python new_crawler.py
```
Enter the Url:
```
Enter URL: https://google.com
```
Output:
```
=== TITLE ===
Example Domain

=== BODY ===
This domain is for use in illustrative examples...

=== LINKS ===
https://www.iana.org/domains/reserved
```

### 2. SimHash Comparator
```bash
python simhash_compare.py
```
```
Enter URL: https://univ.sitare.org
Enter another URL: https://wikipedia.org
```
Output:
```

SimHash 1 : 3f8a21bc44901ac2
SimHash 2 : 1f9b31bc44901bc4

Total Bits Common  : 53 / 64  ← includes zeros
Active Bits Common : 12 / 19  ← accurate
Real Similarity    : 63.15%
```

---

## ⚙️ How It Works

### `new_crawler.py`
| Method | What it does |
|--------|-------------|
| `first_load_the_page()` | Fetches the page using `requests` with browser-like headers |
| `extracting_the_title()` | Parses and returns the `<title>` tag |
| `parsing_the_body()` | Strips scripts/styles, returns clean body text |
| `collecting_all_pointing_urls()` | Collects all valid `http/https` links |

> ⚠️ Some websites block crawlers with **403 ModSecurity** error.
> The crawler uses real browser headers to avoid this.

### `simhash_compare.py`
| Method | What it does |
|----------|-------------|
| `lets_first_grab_the_page_body()` | Fetches and cleans page body |
| `calculating_the_frequency_of_the_words()` | Counts word frequency, removes stop words |
| `calculating_polynomial_hash_of_word()` | 64-bit polynomial rolling hash |
| `lets_calculate_the_simhash_of_the_text()` | Builds SimHash from frequency map |
| `lets_calculate_the_common_bits()` | Compares two hashes bit by bit |

---

## 📐 SimHash Algorithm (4 Steps)

**Step 1** — Count word frequencies (these are the weights)

**Step 2** — Generate 64-bit hash for each word:
$$hash(s) = \sum_{i=0}^{n-1} s[i] \cdot p^i \mod m$$
Where `p = 53`, `m = 2⁶⁴`

**Step 3** — Build 64-dimensional vector V:
```
bit = 1  →  V[i] += frequency
bit = 0  →  V[i] -= frequency
```

**Step 4** — Final fingerprint:
```
V[i] > 0  →  bit = 1
V[i] ≤ 0  →  bit = 0
```

---

## ⚠️ Known Limitations

| Issue | Reason | Fix Applied |
|-------|--------|-------------|
| High fake similarity | Zero bits counted as "common" | Active bits comparison added |
| 403 Blocked | ModSecurity WAF detects bots | Browser-like headers used |
| Stop words noise | "the", "a", "is" inflate similarity | `STOP_WORDS` set used |


---

## 👨‍💻 Author
Made as part of **SEIR Project – Semester 4**
