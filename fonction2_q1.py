def num_test(num):
    if num > 10 :
        return ('greater than 10 ')
    elif  num < 10:
        return ('less than 10')
    elif num == 10 :
        return ('eaqual to 10')
num = int(input('enter a number '))
print(num_test(num))