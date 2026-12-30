express_company = input('请选择快递公司()：')
base_weight = 5.0
base_price = 2.0
extra_price = 2.5

print(f'首重为{base_weight}kg,{base_price}$/kg 续重{extra_price}$/kg')
total_weight = float(input('快递重量(单位:kg)：'))

diff = total_weight - base_weight

abs_diff = (diff ** 2) ** 0.5

extra_weight = (diff + abs_diff) / 2

total_fee = (base_weight * base_price) + (extra_weight * extra_price)

print(f'您选择的快递公司是：{express_company}')
print('请支付: %.2f $' % total_fee)