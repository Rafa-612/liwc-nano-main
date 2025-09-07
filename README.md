# 📘 LIWC Mini

A simple Python tool to calculate the percentage of positive and negative words in a text, using custom emotion dictionaries.

---

## 🚀 Overview
LIWC Mini analyzes a given text and computes the percentage of positive and negative words based on user-provided word lists (`dict_posemo.txt` and `dict_negemo.txt`).  
It is useful for basic sentiment analysis, research, or educational purposes, and is designed for anyone who wants a lightweight alternative to commercial LIWC tools.

---

## 🛠️ Features
- Loads custom positive and negative word dictionaries (supports prefix matching, e.g. `alarm*` matches `alarming`, `alarmed`)
- Reads and analyzes any text file (`input.txt`)
- Calculates and outputs the percentage of positive and negative words in the text
- Simple, fast, and easy to use

---

## 📦 Environment
Python 3.12.2

---

## 📄 Usage

1. Place your emotion dictionaries (`dict_posemo.txt` and `dict_negemo.txt`) and the text file (`input.txt`) in the same directory as the Python script.
2. Run the script:
   ```bash
   python word_analysis.py
   ```
3. The program will output the positive and negative word percentages.

---

## 📁 Dictionary Format

- Each line in `dict_posemo.txt` or `dict_negemo.txt` should contain a word or a prefix ending with `*` (e.g. `alarm*`).
- Prefixes match any word starting with that prefix.

---

## 📝 Example Output

```
Positive percentage: 5.23%
Negative percentage: 2.14%
```

---

## ⚠️ Notes

- Results may differ from commercial LIWC tools due to dictionary differences and matching rules.
- For best results, use comprehensive and well-curated word lists.

---