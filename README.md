# Text Dataset Cleaner

A Python script that reads a sample news-style text corpus, cleans each document, and saves the results to a CSV file.

---

## What it does


| 1 | Reads 25 built-in short news/review texts |
| 2 | Lowercases all text |
| 3 | Removes punctuation and digits |
| 4 | Tokenizes each document into individual words |
| 5 | Removes common English stopwords (e.g. *the*, *is*, *and*) |
| 6 | Drops tokens shorter than 3 characters |
| 7 | Saves results to `cleaned_texts.csv` |

---

## Requirements

- Python 3.8 or higher 

```
pip install nltk
```

---

## How to run

```bash
python clean_text.py
```

That's it. The script will print a confirmation message and create `cleaned_texts.csv` in the same directory.

---

## Output format

The CSV file contains four columns:

| Column | Description |
|--------|-------------|
| `doc_id` | Sequential document number (1–25) |
| `original_text` | The raw input sentence |
| `cleaned_tokens` | Space-separated cleaned tokens |
| `token_count` | Number of tokens after cleaning |



```
