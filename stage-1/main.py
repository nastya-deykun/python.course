base = ['12345', '12346', '12347']

pass_user = input('Enter your password: ')

for i in base:
    if i == pass_user:
        print('You are correct!')
    else:
        print('You are incorrect!')
