money = int(input('老李你有多少钱:'))

# if money >= 500:
#     print('大吃大喝')
#     print('出去玩')
# if money <500:
#     print('没有钱')
# print('回家')
#if后面跟条件需要一个空格 条件后需要一个：
#属于if条件判断的记得加上缩略 一般敲一个tab
#这是if的第一个语法 接下来是else else是if条件不成立的时候执行的代码 类似于数学里面的对立事件
#else不能单走

# if money >= 500:
#     print('大吃大喝')
#     print('出去玩')
# else:print('没有钱')
# print('回家')

#第三个语法 适用于多个条件判断 开端用if 中间elif一直循环 最后else收尾
# if money <100:
#     print('回家')
# elif money <200:
#     print('去小卖铺')
# elif money <300:
#     print('去饭店')
# else:
#     print('去恒山国际')
#注意冒号

if money <100:
    pass#不确定填什么可以填pass，保持语法完整
elif money <200:
    print('去小卖铺')
elif money <300:
    print('去饭店')
else:
    print('去恒山国际')
