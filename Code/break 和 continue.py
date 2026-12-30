# while True:
#     content=input('请输入文本（按Q结束对话）:')
#     if content=='Q':
#         break#终止循环
#     print(content)

#当程序执行到 continue 时，会立即结束“本次”循环，跳过后面的代码，直接进入“下一次”循环

# a=1
# while a<=10:
#     if a%2==0: #如果是判断是否不相等，可以写!=
#         print(a)
#     a = a + 1

#     #过滤17的倍数
# c=0
# while c<=100:
#     c+=1
#     if c%17==0:
#         continue
# #continue 用于跳过当前循环的本次迭代中剩余的代码，强制进入下一次迭代。执行到 continue 时，其后的所有语句均不执行，流程直接跳转。
#     print(c)



a = None
print(a)
print(type(a))