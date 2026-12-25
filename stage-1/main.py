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
