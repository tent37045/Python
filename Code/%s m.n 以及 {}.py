#m.n形式控制宽度和精度 m控制宽度，n控制精度（精度四舍五入，宽度小于数字本身不奏效）
num1=1.16
print("%6.1f" %num1)
num2=3
print('%3.0d'  %num2)
name='tent'
age=18
money=13.140
print(f'我是{name}，我{age}岁，我有{money}块钱')
#f不理会类型，不做精度控制，Python默认去掉多余的0
