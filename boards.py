# boards.py
# Board recipes and prices, the board menu, and pre-orders

import inventory

# Amount of each ingredient on one board (units match ingredients.csv)
board_recipes = {
    "basic":  {"salami": 3, "brie": 2, "crackers": 7, "grapes": 6},
    "medium": {"salami": 6, "prosciutto": 3, "brie": 4, "crackers": 10, "grapes": 9},
    "deluxe": {"salami": 9, "prosciutto": 6, "brie": 6, "crackers": 13, "grapes": 12}
}

# Selling price of each board
board_prices = {"basic": 35.00, "medium": 55.00, "deluxe": 85.00}


# Reads orders.csv into a list of orders. Each order is a dictionary.
def load_orders():
    orders = []
    file = open("orders.csv", "r")
    file.readline()  # skip the header row
    for line in file:
        if line.strip() != "":  # skip blank lines
            parts = line.strip().split(",")
            orders.append({"pickup": parts[0], "customer": parts[1], "board": parts[2],
                           "qty": int(parts[3]), "total": float(parts[4])})
    file.close()
    return orders


# Saves the orders list to orders.csv
def save_orders(orders):
    file = open("orders.csv", "w")
    file.write("pickup,customer,board,qty,total\n")
    for order in orders:
        file.write(order["pickup"] + "," + order["customer"] + "," + order["board"] + "," +
                   str(order["qty"]) + "," + str(order["total"]) + "\n")
    file.close()


# Option 4: shows each board's price and what goes on it
def show_boards(ingredients):
    print("\n--- Board Menu ---")
    for board in board_recipes:
        print("\n" + board.title(), "board: $" + str(board_prices[board]))
        recipe = board_recipes[board]
        for item in recipe:
            print("  ", recipe[item], ingredients[item]["unit"], "of", item)


# Option 5: records a pre-order.
# Checks stock for every ingredient first, then subtracts the ingredients,
# saves the order, and warns if anything drops to its reorder level.
def record_order(ingredients, orders):
    customer = inventory.get_text("Customer name: ").title()
    pickup = inventory.get_date("Pickup date (YYYY-MM-DD): ")
    print("Boards: basic ($35), medium ($55), deluxe ($85)")
    board = input("Board (basic, medium, or deluxe): ").strip().lower()
    while board not in board_recipes:
        print("That board is not on the menu.")
        board = input("Board (basic, medium, or deluxe): ").strip().lower()
    count = inventory.get_whole_number("Number of boards (1-20): ", 1, 20)

    # Check everything before changing stock, so a failed order changes nothing
    recipe = board_recipes[board]
    enough = True
    for item in recipe:
        needed = recipe[item] * count
        if ingredients[item]["qty"] < needed:
            print("Not enough " + item + ": need", needed, ingredients[item]["unit"], "but only have",
                  ingredients[item]["qty"])
            enough = False

    if enough:
        for item in recipe:
            ingredients[item]["qty"] = ingredients[item]["qty"] - recipe[item] * count
        total = round(board_prices[board] * count, 2)
        orders.append({"pickup": pickup, "customer": customer, "board": board, "qty": count, "total": total})
        print("Order recorded for " + customer + ":", count, board, "board(s), pickup", pickup + ", total $" + str(total))
        for item in recipe:
            if ingredients[item]["qty"] <= ingredients[item]["reorder"]:
                print("Reorder alert: " + item + " is down to", ingredients[item]["qty"],
                      ingredients[item]["unit"], "(reorder at " + str(ingredients[item]["reorder"]) + ")")
    else:
        print("Order not recorded. Restock with option 2 first.")
