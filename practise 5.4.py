height=float(input('how tall are you(metres)'))
weight=float(input('how heavy are you(kg)'))
bmi=weight/(height**2)
print(f'your bmi index is {bmi:.2f}')
if bmi<18.5:
    print('you\'re too light')
elif bmi>=18.5 and bmi<25:
    print('conguatulations!youe bmi index is healthy')
elif bmi>=25 and bmi<28:
    print('you\'re kind of fat,please control your weight')
elif bmi>=28 and bmi<32:
    print('you\'re quite fat,please control your weight')
elif bmi>=32:
    print('you\'re extremely fat,please control your weight immediately')