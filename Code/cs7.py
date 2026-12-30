#仅考虑超出首重情况，因为if没学
express_company=input('请选择快递公司(圆通或者顺丰)：')
print('''当包裹总重量超过首重时，超出部分按续重价格计费，求总快递费用。
首重为5kg,2$/kg 续重2.5$/kg''')
base_weight=5
total_weight=float(input('快递重量(单位:kg)：'))
#定义首重为5kg,2$/kg 续重2.5$/kg
extra_weight=( total_weight - base_weight)
total_fee= base_weight*2+ extra_weight*2.5
print('请支付:%.2f'%total_fee)
