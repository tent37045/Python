# name='Jay'
# age = 18
# # %d->往里放数字，数字也可以当字符串。几乎不用
# #%s占位。->往里放字符串占位.
# s="我叫%s，我今年%s岁"%(name,age)
# print(s)

name=input('你是谁：')
age=input('你今年几岁')
s=f'我知道了，你是{name}，今年{age}岁。'
print(s)