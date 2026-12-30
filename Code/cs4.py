num1="""你指间跃动的电光
是我此生不灭的信仰
"""
print(type(num1),num1)
#""""""支持跨行
num2='"你指间跃动的电光 是我此生不灭的信仰"'
print(type(num2),num2)
#单双引号交替使用 也可以\解除"作用
num3="\"你指间跃动的电光 是我此生不灭的信仰\""
print(type(num3),num3)

name4='你指间跃动的电光 '
name5='是我此生不灭的信仰'
print(name4+name5)
print("你好，"+'我是"XXX"'+"我想说"+name4+name5)
name6='我是tent'
name7='，我今年'
age=str(18)
print(name6+name7+age)
#或者age='18'或者不影响计算可以在print里面衔接的时候写成+str(age)
#字符串 无法与 非字符串 衔接