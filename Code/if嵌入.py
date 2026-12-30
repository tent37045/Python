"""逻辑运算符
and:并且，必须保证左右两端同时成立，结果才是True
x1 and x2 如果x1是假.结局一定是假

or 或者，左右两端有一个成立。结果就是True
x1 or x2如果x1是真.结局一定是真

not:不，不真->假，不假->真
not x
如果x是假，计算的结果就是真
并且注意 and 和 or 再判断时按顺序来 前面满足后面就不会运行"""



# name=input('你是谁：')
# if name == 'tent':
#     hobby=input('你的爱好是什么')
#     if hobby=='编程':
#         print('你是tent')
#     else:print('你不是tent')
# else:
#     print("我不认识你")


# username=input('请输入用户名：')
# password=input('请输入密码：')
# if username=='tent' and password=='114514':
#     print('登录成功')
# else: print('登录错误，请检查用户名或密码错误')

'''color=input("草莓都有什么颜色：")
if color =='绿色' or '白色' or '红色':
    print('你说得对')
else: print('你认真的吗')
Python 中 or 运算符的执行顺序是这样的：

先计算 color == '绿色'，结果是 True 或 False

然后用这个结果去 or '白色'

因为 非空字符串 '白色' 在布尔上下文中被视为 True

所以无论 color == '绿色' 是 True 还是 False，False or '白色' 的结果都是 '白色'（Truthy）

整个表达式最终结果为 True
'''

user_name =input('请输入用户名：')
if not user_name:
    print('用户名不能为空！')
else: print('你好，%s'%user_name)

age=input('你的年龄是多大：')
age=int(age)
if age >=18 :
    print('你是成年人')
if not age >=18 :
    print('你不是成年人')
