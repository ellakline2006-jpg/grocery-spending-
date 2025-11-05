 total = 0
... print("Enter items (type 'done' to finish):")
...
... while True:
...     item = input("Item: ")
...     if item.lower() == "done":
...         break
...     price = float(input("Price: $"))
...     qty = int(input("Quantity: "))
...     total += price * qty
...
... print(f"\nTotal grocery spending: ${total:.2f}")

Enter items (type 'done' to finish):
Item: shampoo
Price: $20
Quantity: 1
Item: conditioner
Price: $20
Quantity: 1
Item: done
Total grocery spending: $40.00
Enter items (type 'done' to finish):
