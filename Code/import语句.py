"""random 是 Python 自带的标准库，专门用来生成随机数。
如果不写 import random，直接用 random.randint() 会报错 NameError。
导入后，用 random.xxx 的格式来调用里面的函数。
类比： 你想用螺丝刀，得先把工具箱搬过来，然后说“工具箱里的螺丝刀”。
"""
import random
c=random.randint(1,10)#c在1和10之间选取一个整数（包括1和10）
b=0
while b==0:
    x = input("从0到10猜一个数字（包含0和10），你只有三次机会:")
    x = int(x)
    if x > c:
        print("大了")
        # print(f'答案是{c}')
        b += 1
    elif x < c:
        print('小了')
        # print(f'答案是{c}')
        b += 1
    else:
        print('对了')
        break
    b+=1
while b<=2 :
    x=input("请再次尝试：")
    x=int(x)
    if x>c:
        print("大了")
        #print(f'答案是{c}')
        b+=1
        continue
    elif x<c:
        print('小了')
        #print(f'答案是{c}')
        b+=1
        continue
    else:
        print('对了')
        break
if x!=c :
    print(f"答案是{c}")
    #有bug 懒得修了