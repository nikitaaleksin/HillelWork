#Перевірити чи є парним чи ні


def is_even(digit):
    if digit % 2 == 0:
        return True
    else:

        return False




assert is_even(2) == True, 'Test1'
assert is_even(5) == False, 'Test2'
assert is_even(0) == True, 'Test3'
print('OK')





#Знайти перше слово
def first_word(text):
    text = text.replace(',', ' ').replace('.', ' ')
    words = text.split()
    return words[0]





assert first_word("Hello world") == "Hello", 'Test1'
assert first_word("greetings, friends") == "greetings", 'Test2'
assert first_word("don't touch it") == "don't", 'Test3'
assert first_word("..., and so on ...") == "and", 'Test4'
assert first_word("hi") == "hi", 'Test5'
assert first_word("Hello.World") == "Hello", 'Test6'
print('OK')





#Генераторна функція




def pow(x):
    return x ** 2

def some_gen(begin, end, func):
    current = begin
    for  i in range(end):
        yield current
        current = func(current)




from inspect import isgenerator

gen = some_gen(2, 4, pow)
assert isgenerator(gen) == True, 'Test1'
assert list(gen) == [2, 4, 16, 256], 'Test2'
print('OK')


