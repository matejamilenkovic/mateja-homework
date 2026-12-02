def func(w):
    ns = ''
    for letter in w:
        if letter.isupper():
            ns = ns + letter
    return(ns)

word = input('please enter a word: ')
value = func(word)
print(value)
