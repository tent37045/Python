a=[1,2,3,4,5,6]
for name in a:
    print(name)
print(name)
b="1234567"
for n in b:#b需要是字符串
    print(n)
print(n)

#打到某一个值停止
c='abcdefghijklmnopqrstuvwxyz'
for m in c:
    if m == 'l' :
        break
    print(m)
print(m)
#打印到某一个值跳过去，用continue
d="1234567890"
for o in d:
    if o == '6' :
        continue
    print(o)
