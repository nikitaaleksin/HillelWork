#Визначити популярність певних слів у тексті
def popular_words (text, words):
    lower_text = text.lower().split()
    result = []
    for word in words:
        result[word] = lower_text.count(word)
    return result







text_example = '''When I was One I had just begun When I was Two I was nearly'''
search_words = ['i', 'was', 'three', 'near']
print('OK')


#Різниця між числами
def difference(*args):
    if not args:
        return 0
    result = max(args) - min(args)
    return round(result,2 )




assert difference(1, 2, 3) == 2, 'Test1'
assert difference(5, -5) == 10, 'Test2'
assert difference(10.2, -2.2, 0, 1.1, 0.5) == 12.4, 'Test3'
assert difference() == 0, 'Test4'
print('OK')


