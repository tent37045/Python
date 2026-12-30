# # while可以重复运行同一段代码 而且可以控制循环次数
# c=1
# while c<=10:
#     print(c,'114514')
#     c+=1
#from importlib.metadata import pass_none(这是干啥的)

#1~100 筛选17的倍数
# c=1
# while c<=100:
#     c+=1
#     if c%17==0:
#         print(c)

#计算1+2+3+...+100
c=1
n=0
while c<=100:
    n=n+c
    c+=1 #c=c+1
print(n)
#最好记住

#1-2+3-4+...+99的和
a=1
s=0
while c<=99:
    if a %2==1:
        s=s+a
    else:
        s=s-a
print(s)
#1-3+5-7+9...99
e=1
S=0
while e<=99:
    if e % 4==1:
        S=S+e
    if e % 4==3:
        S=S-e
    e=e+2
print(S)
#(—1)的n次方 控制规律性的正负 可以用fu=-fu 一直循环下去就是正负交替