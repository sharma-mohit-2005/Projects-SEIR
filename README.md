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
Enter any URL when prompted. It will print:
- Page **Title**
- Page **Body** text
- All **Links** found on the page

### 2. SimHash Comparator
```bash
python simhash_compare.py https://example.com https://wikipedia.org
```
It will print the SimHash of both pages and how many bits are common.

---

## ⚙️ How It Works

### `new_crawler.py`
| Method | What it does |
|--------|-------------|
| `first_load_the_page()` | Fetches the page using `requests` |
| `extracting_the_title()` | Parses and returns the `<title>` tag |
| `parsing_the_body()` | Strips scripts/styles, returns clean body text |
| `collecting_all_pointing_urls()` | Collects all valid `http/https` links |

### `simhash_compare.py`
| Function | What it does |
|----------|-------------|
| `poly_hash(word)` | 64-bit polynomial rolling hash using `p=53, m=2⁶⁴` |
| `compute_simhash(text)` | Counts word frequency → computes weighted SimHash |
| `common_bits(h1, h2)` | XORs two hashes → counts matching bits |

---

## 📐 Hash Formula Used

$$hash(s) = \sum_{i=0}^{n-1} s[i] \cdot p^i \mod m$$

Where:
- `s[i]` = ASCII value of character at position `i`
- `p = 53`
- `m = 2⁶⁴`

---

## 📊 Sample Output

```
SimHash URL1 : a3f2bc4e...
SimHash URL2 : a3f09c4e...

Bits in Common : 54 / 64
Similarity     : 84.37%
```

---

## 👨‍💻 Author
Made as part of **SEIR Project – Semester 4**
