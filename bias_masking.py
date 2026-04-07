def mask(text):
    remove_words = ["mr","mrs","he","she"]
    for word in remove_words:
        text = text.replace(word,"")
    return text