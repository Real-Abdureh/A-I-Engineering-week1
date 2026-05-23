"""
clean_text.py
-------------
Reads a built-in sample corpus of 25 short news-style texts, cleans each
one, and saves the result to cleaned_texts.csv.

Cleaning steps:
  1. Lowercase
  2. Remove punctuation & digits
  3. Tokenize (whitespace / regex split — no external downloads needed)
  4. Remove English stopwords (bundled list, no internet required)
  5. Drop tokens shorter than 3 characters

Dependencies: Python 3.8+ standard library only (re, csv, pathlib).
Optional: install nltk for richer tokenisation (the script uses it
automatically if it is available and the data files are present).
"""

import re
import csv
import pathlib

#Bundled English stopwords (common subset — no NLTK download needed)
_BUILTIN_STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "in", "on", "at", "to",
    "for", "of", "with", "by", "from", "is", "it", "its", "be", "was",
    "are", "were", "been", "has", "have", "had", "do", "does", "did",
    "will", "would", "could", "should", "may", "might", "shall", "can",
    "not", "no", "nor", "so", "yet", "both", "either", "each", "than",
    "that", "this", "these", "those", "which", "who", "whom", "whose",
    "when", "where", "why", "how", "all", "any", "few", "more", "most",
    "other", "some", "such", "into", "through", "during", "before",
    "after", "above", "below", "up", "down", "out", "off", "over",
    "then", "once", "here", "there", "about", "against", "between",
    "i", "me", "my", "we", "our", "you", "your", "he", "his", "she",
    "her", "they", "them", "their", "what", "as", "just", "also",
}

# Try to upgrade to NLTK stopwords if available
try:
    from nltk.corpus import stopwords as _nltk_sw
    STOP_WORDS = set(_nltk_sw.words("english"))
except Exception:
    STOP_WORDS = _BUILTIN_STOPWORDS


def _tokenize(text: str) -> list[str]:
    """Simple regex tokeniser — works without NLTK data files."""
    try:
        from nltk.tokenize import word_tokenize
        return word_tokenize(text)
    except Exception:
        return re.findall(r"[a-z]+", text)


#  Sample corpus (25 short texts so the script needs zero extra deps)
SAMPLE_TEXTS = [
    "The quick brown fox jumps over the lazy dog.",
    "Artificial intelligence is transforming the way we work and live.",
    "Scientists have discovered a new species of deep-sea fish near the Pacific Rim.",
    "The stock market closed higher on Tuesday amid positive earnings reports.",
    "A new study suggests that regular exercise can improve mental health significantly.",
    "The president signed the new climate bill into law after months of debate.",
    "Heavy rainfall caused flooding across several regions in the south.",
    "Tech giants are investing billions in quantum computing research.",
    "The film won three Academy Awards including Best Picture and Best Director.",
    "Local farmers are struggling due to prolonged drought conditions this summer.",
    "Researchers developed a vaccine that shows 90% efficacy in early trials.",
    "The city council approved a new public transportation plan for the metro area.",
    "An archaeological team unearthed ancient coins dating back to the Roman Empire.",
    "Electric vehicle sales have surpassed traditional car sales in several markets.",
    "A major cyberattack disrupted services at multiple government agencies overnight.",
    "The basketball team clinched the championship title in an overtime thriller.",
    "Rising inflation is putting pressure on household budgets across the country.",
    "A record number of tourists visited the national park during the holiday weekend.",
    "The tech startup raised $50 million in its latest funding round.",
    "New guidelines recommend reducing sugar intake to lower diabetes risk.",
    "Astronauts completed a six-hour spacewalk to repair the space station's solar panels.",
    "The novel topped bestseller lists in over twenty countries simultaneously.",
    "Police arrested three suspects in connection with the downtown bank robbery.",
    "Community volunteers planted over a thousand trees in the city park last weekend.",
    "The university announced a new scholarship programme for first-generation students.",
]


def clean(text: str) -> list[str]:
    """Return a list of cleaned tokens from *text*."""
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)   # remove punctuation & digits
    tokens = _tokenize(text)
    tokens = [t for t in tokens if t not in STOP_WORDS and len(t) > 2]
    return tokens


def main():
    output_path = pathlib.Path("cleaned_texts.csv")

    rows = []
    for idx, raw in enumerate(SAMPLE_TEXTS, start=1):
        tokens = clean(raw)
        rows.append(
            {
                "doc_id": idx,
                "original_text": raw,
                "cleaned_tokens": " ".join(tokens),
                "token_count": len(tokens),
            }
        )

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["doc_id", "original_text", "cleaned_tokens", "token_count"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"✅  Saved {len(rows)} cleaned documents → {output_path.resolve()}")
    print(f"    Columns: doc_id | original_text | cleaned_tokens | token_count")


if __name__ == "__main__":
    main()
