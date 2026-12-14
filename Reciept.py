print("=" * 40)
print("        MY SHOP RECEIPT")
print("=" * 40)

items = []
grand_total = 0


n = int(input("How many items? "))

for i in range(1, n + 1):
               print(f"\n--- Item {i} ---")
               name = input ("Name of item: ")
               quantity = int(input("Quantity: "))
               unit_price = float(input("Unit price (FCFA): "))

               total = quantity * unit_price
               grand_total += total


               items.append([i, name, quantity, unit_price, total])

print("\n" + "=" * 55)
print("                  RECIEPT")
print("=" * 55)
print(f"{'S/N':<5} {'ITEM':<15} {'QTY':<5} {'UNIT PRICE':<12} {'TOTAL':<10}")
print("-" * 55)

for item in items:
               serial, name, qty,price, total = item
               print(f"{serial:<5} {name:<15} {qty:<5} {price:<12.2f} {total:<10.2f}")
print("-" * 55)
print(f"{'GRAND TOTAL:':<37} {grand_total:.2f} FCFA")
print("=" * 55)
print("     Thank you for shopping with us!")
print("=" * 55)               
               
      
