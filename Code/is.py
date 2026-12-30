a=input("请输入密码：")
c=int(a)
b=999
if c is b:
    print('密码正确')
else:
    print("密码错误")
#is 还要比较储存位置，确定用户输入内容的正确使用==
#相同运算符从前往后进行，不同先（）not and or

# False or True or False
# or 运算遵循 “一真则真” 和 “短路运算” 规则：
# False or True → 结果为 True（因为只要有一个真就是真）。
# 接着算 True or False → 结果依然是 True（已经为真，后面的 False 不影响结果）。
# 因此，最终 print 输出的是 True。
