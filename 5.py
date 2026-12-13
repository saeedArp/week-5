warehouse = {}

while True:
    print("\n1.Add  2.Sell  3.Report  4.Low stock  5.Total value  0.Exit")
    choice = input("Choice: ")

    if choice == "1":
        name = input("Product: ")
        if name in warehouse:
            warehouse[name]["count"] += int(input("Count: "))
        else:
            warehouse[name] = {"price": float(input("Price: ")), "count": int(input("Count: "))}
        print("Saved.")

    elif choice == "2":
        name = input("Product: ")
        if name in warehouse:
            qty = int(input("Qty: "))
            if qty <= warehouse[name]["count"]:
                warehouse[name]["count"] -= qty
                print("Sold:", qty * warehouse[name]["price"])
            else:
                print("Not enough.")
        else:
            print("Not found.")

    elif choice == "3":
        for n in warehouse:
            print(n, warehouse[n]["price"], warehouse[n]["count"])

    elif choice == "4":
        for n in warehouse:
            if warehouse[n]["count"] < 5:
                print(n, warehouse[n]["count"])

    elif choice == "5":
        print("Total:", sum(warehouse[n]["price"] * warehouse[n]["count"] for n in warehouse))

    elif choice == "0":
        break

    else:
        print("Invalid.")