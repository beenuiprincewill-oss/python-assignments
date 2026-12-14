items_cost_total = sum(items_cost)
if items_cost_total > 10000:
    discount = 0.30 * items_cost_total
    total_cost = items_cost_total - discount
    print(f"Total purchase = {total_cost} frs\nThanks for your patronage")
elif (len(items_cost) > 5) and (items_cost_total > 4000):
    discount = 0.15 * items_cost_total
    total_cost = items_cost_total - discount
    print(f"Total purchase = {total_cost} frs\nThanks for your patronage")
elif items_cost_total > 5000:
    discount = 0.10 * items_cost_total
    total_cost = items_cost_total - discount
    print(f"Total purchase = {total_cost} frs\nThanks for your patronage")
else:
    total_cost = items_cost_total
    print(f"Total purchase = {total_cost} frs\nThanks for your patronage")
