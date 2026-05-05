import random

NAME1 = 'Claudius'
NAME2 = 'Greg' #bot

pencils = input('How many pencils would you like to use:')
while not pencils.isdecimal() or int(pencils) < 1:
    if not pencils.isdecimal():
        pencils = input('The number of pencils should be numeric')
    elif int(pencils) < 1:
        pencils = input('The number of pencils should be positive')

pencils = int(pencils)

first = input('Who will be first (Claudius, Greg):')
while first != NAME1 and first != NAME2:
    first = input(f'Choose between {NAME1} and {NAME2}')

print(pencils * '|')
taken = 0

while pencils > 0:
    if first == 'Claudius':
        taken = input(f"{first}'s turn:")
    elif first == 'Greg':
        print(f"{first}'s turn:")
        if pencils == 1:
            taken = '1'
        elif pencils % 4 == 0:
            taken = '3'
        elif pencils % 4 == 3:
            taken = '2'
        elif pencils % 4 == 2:
            taken = '1'
        elif pencils % 4 == 1:
            taken = str(random.randint(1, 3))
        print(taken)
    while taken not in ['1', '2', '3'] or int(taken) > pencils:
        if taken not in ['1', '2', '3']:
            taken = input("Possible values: '1', '2', '3'")
        elif int(taken) > pencils:
            taken = input('Too many pencils were taken')
    pencils -= int(taken)
    if pencils > 0:
        print(pencils * '|')
    if first == NAME1:
        first = NAME2
    elif first == NAME2:
        first = NAME1

print(f'{first} won!')