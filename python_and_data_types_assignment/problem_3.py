def format_languages_sentence(languages):
    languages = tuple(languages[:3])
    sentence = f"My top 3 programming languages are {languages[0]}, {languages[1]}, and {languages[2]}."
    print(sentence)
    return sentence

