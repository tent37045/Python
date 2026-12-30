s="0123456789"#：整数不能搜索和切片
print(s[9])#索引从0开始
print(s[-1])#索引也可以从右向左
print(s[0:4])#切片语法：[start:end] end永远取不到
print(s[:3])#start什么也不写，默认从最左边开始
print(s[2:])#同理
print(s[:])#从头到尾打一遍
print(s[-6:-1])#负数同理
print(s[::2])#[start:end:每几个出来1个] step是负数，从右往左。反之从左往右。
print(s[::-1])
b="上海自来水来自海上"#检查文本是否是回文
b1=b[::-1]
if b1==b:
    print("是回文。")
else:
    print("不是回文。")