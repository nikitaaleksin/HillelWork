def popular_words (text, words):
    lower_text = text.lower().split()
    result = []
    for word in words:
        result[word] = lower_text.count(word)
    return result

text_example = '''When I was One I had just begun When I was Two I was nearly'''
search_words = ['i', 'was', 'three', 'near']
print('OK')