# reports.py - turns the orders list into a text report and charts

import matplotlib.pyplot as plt
from boards import board_recipes


# Adds up one number (like "qty" or "total") for each group (like "board" or "pickup").
# Example: total_by(orders, "board", "qty") gives how many of each board were sold.
def total_by(orders, group, number):
    totals = {}
    for order in orders:
        key = order[group]
        if key in totals:
            totals[key] = totals[key] + order[number]
        else:
            totals[key] = order[number]
    return totals


# Adds up how much of each ingredient all the orders used, using the board recipes.
def ingredient_usage(orders):
    totals = {}
    for order in orders:
        recipe = board_recipes[order["board"]]
        for item in recipe:
            used = recipe[item] * order["qty"]
            if item in totals:
                totals[item] = totals[item] + used
            else:
                totals[item] = used
    return totals


# Returns the key with the biggest value in a totals dictionary.
def top_key(totals):
    top = ""
    for key in totals:
        if top == "" or totals[key] > totals[top]:
            top = key
    return top


# Prints a summary of all pre-orders: totals, average, top board, and totals for each group.
def show_report(orders):
    if len(orders) == 0:
        print("\nNo pre-orders recorded yet.")
    else:
        total_boards = 0
        total_revenue = 0
        for order in orders:
            total_boards = total_boards + order["qty"]
            total_revenue = total_revenue + order["total"]
        average = total_revenue / len(orders)

        sold = total_by(orders, "board", "qty")
        revenue = total_by(orders, "board", "total")
        usage = ingredient_usage(orders)
        top_board = top_key(sold)
        top_item = top_key(usage)

        print("\n--- Pre-Order Report ---")
        print("Orders recorded:      ", len(orders))
        print("Boards sold:          ", total_boards)
        print("Total revenue:         $", round(total_revenue, 2))
        print("Average per order:     $", round(average, 2))
        print("Top board:            ", top_board, "(", sold[top_board], "boards )")
        print("Most-used ingredient: ", top_item, "(", usage[top_item], ")")

        print("\nBoards sold and revenue by board:")
        for board in sold:
            print("  ", board, sold[board], "boards  $", round(revenue[board], 2))

        print("\nIngredients used by all orders:")
        for item in usage:
            print("  ", item, usage[item])


# Draws a bar chart of ingredient usage and a line chart of boards due by pickup date.
# Saves both charts as .png files.
def show_charts(orders):
    if len(orders) == 0:
        print("\nNo pre-orders recorded yet, so there is nothing to chart.")
    else:
        usage = ingredient_usage(orders)
        items = []
        amounts = []
        for item in usage:
            items.append(item)
            amounts.append(usage[item])

        by_date = total_by(orders, "pickup", "qty")
        dates = sorted(by_date)  # YYYY-MM-DD dates sort in calendar order
        boards_due = []
        for date in dates:
            boards_due.append(by_date[date])

        plt.figure()
        plt.bar(items, amounts)
        plt.title("Ingredients Used by Pre-Orders")
        plt.xlabel("Ingredient")
        plt.ylabel("Amount Used (slices, oz, or pieces)")
        plt.tight_layout()
        plt.savefig("ingredient_usage.png")

        plt.figure()
        plt.plot(dates, boards_due, marker="o")
        plt.title("Boards Due for Pickup by Date")
        plt.xlabel("Pickup Date")
        plt.ylabel("Boards Due")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("boards_by_date.png")

        print("\nCharts saved as ingredient_usage.png and boards_by_date.png")
        plt.show()
