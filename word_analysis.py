import os

def load_word_set(filepath):
    """
    Loads words and prefixes from a dictionary file.
    Returns two sets: exact words and prefixes.
    """
    words = set()
    prefixes = set()
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip()
            if not word:
                continue
            if word.endswith('*'):
                prefixes.add(word[:-1].lower())
            else:
                words.add(word.lower())
    return words, prefixes

def count_emotion_words(text, pos_words, pos_prefixes, neg_words, neg_prefixes):
    """
    Counts positive and negative words in the text.
    Returns positive and negative percentages.
    """
    import re
    tokens = re.findall(r'\b\w+\b', text.lower())
    total = len(tokens)
    if total == 0:
        return 0.0, 0.0

    pos_count = 0
    neg_count = 0
    for token in tokens:
        if token in pos_words or any(token.startswith(pref) for pref in pos_prefixes):
            pos_count += 1
        if token in neg_words or any(token.startswith(pref) for pref in neg_prefixes):
            neg_count += 1

    pos_percent = pos_count / total * 100
    neg_percent = neg_count / total * 100
    return pos_percent, neg_percent

if __name__ == "__main__":
    base_path = os.path.dirname(os.path.abspath(__file__))
    neg_path = os.path.join(base_path, "dict_negemo.txt")
    pos_path = os.path.join(base_path, "dict_posemo.txt")
    input_path = os.path.join(base_path, "input.txt")

    pos_words, pos_prefixes = load_word_set(pos_path)
    neg_words, neg_prefixes = load_word_set(neg_path)

    with open(input_path, 'r', encoding='utf-8') as f:
        text = f.read()

    pos_percent, neg_percent = count_emotion_words(
        text, pos_words, pos_prefixes, neg_words, neg_prefixes
    )

    print(f"Positive percentage: {pos_percent:.2f}%")
    print(f"Negative percentage: {neg_percent:.2f}%")
