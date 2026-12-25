base = ['12345', '12346', '12347']

pass_user = input('Enter your password: ')

for i in base:
    if i == pass_user:
        print('You are correct!')
    else:
        print('You are incorrect!')
        #ПроверкаПароля


base = ['12345', '12346', '12347']

pass_user = input('Enter your password: ')

for i in range(len(base)):
    if base[i] == pass_user:
        print(f'You are correct! - iter {i+1}')
        break
        #ПроверкаПароляПоСчету


base = ['12345', '12346', '12347']

is_run = True

while is_run:
    pass_user = input('Enter your password: ')
    for item in base:
        if pass_user == item:
            print('You are correct!')
            is_run = False
        else:
            print(f'Your password {pass_user} is incorrect!')
            break


import random
result = False

var = input('Введите "орел" или "решка": ')
if var == 'орел':
    var = 1
else:
    var == 0
cast = random.randint(0, 1)
if var == cast:
    result = True
    print('Победа')
else:
    result = False
    print('Поражение')
    #ИграОрелИлиРешка


import random

var = input('Введите "орел" или "решка": ')
var = 1 if var == 'орел' else 0

cast = random.randint(0, 1)

if var == cast:
    print('Победа')
else:
    print('Поражение')
    #Упрощенно
