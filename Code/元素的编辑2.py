'''查找与统计'''
#8. index(x) — 查找元素第一次出现的索引
a=[1,2,3,4,5]
print(a.index(1))
#9. count(x) — 统计元素出现次数
b=[1,1,4,5,1,4]
print(b.count(0))
#10. in — 判断元素是否存在
c=[1,2,3,4,5,6,7,8,9]
print(0 in c)
'''排序与反转'''
#11. sort() — 原地排序（改变原列表）
d=[1,2,3,4,5,6,7,8,9]
d.sort(reverse=True)
print(d)
e=[3,9,6]
e.sort()
print(e)
e.sort(reverse=True)
print(e)