restaurants = ["Food Plaza", "Tasty Bites", "Spice Hub"]

food_menu = {
    "Food Plaza": {
        "Pizza": 250,
        "Burger": 150,
        "Fries": 100
    },
    "Tasty Bites": {
        "Biryani": 220,
        "Chicken Fry": 180,
        "Cool Drink": 50
    },
    "Spice Hub": {
        "Dosa": 80,
        "Idli": 60,
        "Poori": 70
    }
}

cart = []
orders = []


def show_restaurants():
    print("\nRestaurants")
    for i, r in enumerate(restaurants, 1):
        print(i, ".", r)


def show_menu(name):
    if name in food_menu:
        print("\nMenu")
        for item, price in food_menu[name].items():
            print(item, "-", price)
    else:
        print("Restaurant Not Found")


while True:

    print("\n========== MAIN MENU ==========")
    print("1.Admin")
    print("2.User")
    print("3.Exit")

    try:
        ch = int(input("Enter Choice : "))
    except:
        print("Enter Numbers Only")
        continue

    if ch == 1:

        while True:

            print("\n------ ADMIN MENU ------")
            print("1.View Restaurants")
            print("2.Add Restaurant")
            print("3.Add Food")
            print("4.Update Price")
            print("5.Delete Food")
            print("6.View All Menus")
            print("7.Delete Restaurant")
            print("8.Back")

            try:
                op = int(input("Enter Choice : "))
            except:
                print("Enter Numbers Only")
                continue

            if op == 1:
                show_restaurants()

            elif op == 2:

                name = input("Restaurant Name : ").title()

                if name in restaurants:
                    print("Already Exists")
                else:
                    restaurants.append(name)
                    food_menu[name] = {}
                    print("Restaurant Added")

            elif op == 3:

                name = input("Restaurant Name : ").title()

                if name in food_menu:

                    item = input("Food Name : ").title()
                    price = int(input("Price : "))

                    food_menu[name][item] = price
                    print("Food Added")

                else:
                    print("Restaurant Not Found")

            elif op == 4:

                name = input("Restaurant Name : ").title()

                if name in food_menu:

                    item = input("Food Name : ").title()

                    if item in food_menu[name]:
                        price = int(input("New Price : "))
                        food_menu[name][item] = price
                        print("Price Updated")
                    else:
                        print("Food Not Found")

                else:
                    print("Restaurant Not Found")

            elif op == 5:

                name = input("Restaurant Name : ").title()

                if name in food_menu:

                    item = input("Food Name : ").title()

                    if item in food_menu[name]:
                        del food_menu[name][item]
                        print("Food Deleted")
                    else:
                        print("Food Not Found")

                else:
                    print("Restaurant Not Found")

            elif op == 6:

                for r in restaurants:
                    print("\n", r)

                    if len(food_menu[r]) == 0:
                        print("No Foods")

                    else:
                        for item, price in food_menu[r].items():
                            print(item, "-", price)

            elif op == 7:

                name = input("Restaurant Name : ").title()

                if name in restaurants:
                    restaurants.remove(name)
                    del food_menu[name]
                    print("Restaurant Deleted")
                else:
                    print("Restaurant Not Found")

            elif op == 8:
                break

            else:
                print("Invalid Choice")

    elif ch == 2:

        while True:

            print("\n------ USER MENU ------")
            print("1.View Restaurants")
            print("2.View Menu")
            print("3.Add To Cart")
            print("4.View Cart")
            print("5.Remove Item")
            print("6.Clear Cart")
            print("7.Place Order")
            print("8.Order History")
            print("9.Back")

            try:
                op = int(input("Enter Choice : "))
            except:
                print("Enter Numbers Only")
                continue

            if op == 1:
                show_restaurants()

            elif op == 2:

                name = input("Restaurant Name : ").title()
                show_menu(name)

            elif op == 3:

                name = input("Restaurant Name : ").title()

                if name in food_menu:

                    show_menu(name)

                    item = input("Food Name : ").title()

                    if item in food_menu[name]:

                        qty = int(input("Quantity : "))

                        found = False

                        for c in cart:
                            if c["Restaurant"] == name and c["Item"] == item:
                                c["Qty"] += qty
                                found = True
                                break

                        if not found:
                            cart.append({
                                "Restaurant": name,
                                "Item": item,
                                "Price": food_menu[name][item],
                                "Qty": qty
                            })

                        print("Added To Cart")

                    else:
                        print("Food Not Found")

                else:
                    print("Restaurant Not Found")

            elif op == 4:

                if len(cart) == 0:
                    print("Cart Empty")

                else:

                    total = 0

                    print("\nCart")

                    for c in cart:

                        amount = c["Price"] * c["Qty"]
                        total += amount

                        print(c["Restaurant"], "-", c["Item"], "-", c["Qty"], "-", amount)

                    print("Total =", total)

            elif op == 5:

                item = input("Food Name : ").title()

                found = False

                for c in cart:
                    if c["Item"] == item:
                        cart.remove(c)
                        found = True
                        print("Item Removed")
                        break

                if not found:
                    print("Item Not Found")

            elif op == 6:

                cart.clear()
                print("Cart Cleared")

            elif op == 7:

                if len(cart) == 0:
                    print("Cart Empty")

                else:

                    for c in cart:
                        orders.append(c.copy())

                    cart.clear()

                    print("Order Placed Successfully")

            elif op == 8:

                if len(orders) == 0:
                    print("No Orders")

                else:

                    total = 0

                    for o in orders:

                        amount = o["Price"] * o["Qty"]
                        total += amount

                        print(o["Restaurant"], "-", o["Item"], "-", o["Qty"], "-", amount)

                    print("Total Spent =", total)

            elif op == 9:
                break

            else:
                print("Invalid Choice")

    elif ch == 3:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
