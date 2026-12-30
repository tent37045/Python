#DeepSeek写的
express_company = "海鸥速运"
base_weight = 1
base_fee = 12.00
extra_weight_price = 6.10
total_weight = 4.5

excess = total_weight - base_weight
extra_weight = (excess + (excess**2)**0.5) / 2
total_fee = base_fee + extra_weight * extra_weight_price

print(f"快递公司：{express_company}，首重{base_weight}kg费用：{base_fee:.2f}")
print(f"续重单价：{extra_weight_price:.2f}元/kg，包裹总重量{total_weight:.1f}kg，总运费达到：{total_fee:.2f}元")