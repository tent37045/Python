text1 ='345'
print('12%s67'%text1)
''' % 表示后面的%__插入的地方
%s表示将内容转换成字符串
%f浮点型 %d整数'''
text2="我是tent，我%s岁"
print(text2 %18)
#多个变量用括号，而且按顺序排列用,分开
text3='12%s4%s6%s8'
print(text3 %(3,5,7))

name='tent'
money=11451.4
age=18
print('我是%s，我%d岁，我有%f块钱' %(name,age,money))