#range(起始, 结束, 步长)左闭右开
for i in range(0,10,1+1):
    print(i)
for o in range(10,0,-1):#步长为负数，倒序排列 注意，步长为负数要注意 起始和结束的数值 步长为负时，起始必须大于结束，否则 range 为空。
    print(o)

#range生成的不是列表，想转成列表操作如下
a=list(range(0,10,1))
print(a)
#range支持索引和切片
b=range(10,0,-1)
print(b[1])
