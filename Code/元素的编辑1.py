
#1. append(x) — 在末尾添加一个元素
arcaea=[0,1,2,3,4]
arcaea.append(5)
print(arcaea)
#2. insert(i, x) — 在指定位置插入x
a=[1,3,4,5]
a.insert(1,2)
print(a)
#3. extend(列表) — 把另一个列表的所有元素加到末尾
#注意： append([3,4]) 会把整个列表当成一个元素塞进去，extend 是拆开逐个加 举例如下
arcaea.append([1,2,3])
print(arcaea)
#extend
a.extend([1,2,3])
print(a)
'''元素的删除'''
#1.remove(x) — 删除列表中第一个值为x的元素。如果元素不存在，会报错 ValueError
a.remove(1)
print(a)
#2. pop(i) — 删除指定索引位置的元素，并返回它(意思就是先把元素从列表取出，然后将去除值赋予给某个变量，当然不接也不会有问题)
X=a.pop(1)
print(X)
# 不写索引，默认删最后一个
x=a.pop()
print(x)
#3.  del 语句 — 按索引删除
b=[0,1,2,3,4,5]
#del b [1]
del b[0:3]
print(b)
#4.7. clear() — 清空整个列表
b.clear()#括号必须空着
print(b)
#如果要修改其中元素，操作如下
c=[1,1,2,3,4,5]
c[0]=0
print(c)