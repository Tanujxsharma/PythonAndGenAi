def reverse_words(sentence):
    """Reverse each word in a sentence while keeping word order."""
    return " ".join(word[::-1] for word in sentence.split())

