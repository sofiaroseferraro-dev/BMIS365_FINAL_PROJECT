# reports.py - turns the orders and waste lists into a text report and charts

import matplotlib.pyplot as plt
import boards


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
        recipe = boards.board_recipes[order["board"]]
        for item in recipe:
            used = recipe[item] * order["qty"]
            if item in totals:
                totals[item] = totals[item] + used
            else:
                totals[item] = used
    return totals


# Works out the dollar cost of the ingredients all the orders used.
def ingredient_cost(orders, ingredients):
    usage = ingredient_usage(orders)
    costs = {}
    for item in usage:
        costs[item] = round(usage[item] * ingredients[item]["cost"], 2)
    return costs


# Returns the key with the biggest value in a totals dictionary.
def top_key(totals):
    top = ""
    for key in totals:
        if top == "" or totals[key] > totals[top]:
            top = key
    return top


# Returns the pickup dates in calendar order (YYYY-MM-DD text sorts in calendar order).
def pickup_dates(orders):
    return sorted(total_by(orders, "pickup", "qty"))


# Prints a summary of all pre-orders: totals, average, top board, waste,
# and totals for each board and each ingredient.
def show_report(orders, waste, ingredients):
    if len(orders) == 0:
        print("\nNo pre-orders recorded yet. Record one with option 5.")
    else:
        total_boards = 0
        total_revenue = 0
        for order in orders:
            total_boards = total_boards + order["qty"]
            total_revenue = total_revenue + order["total"]
        average = total_revenue / len(orders)

        waste_cost = 0
        for entry in waste:
            waste_cost = waste_cost + entry["cost"]

        sold = total_by(orders, "board", "qty")
        revenue = total_by(orders, "board", "total")
        usage = ingredient_usage(orders)
        costs = ingredient_cost(orders, ingredients)
        top_board = top_key(sold)
        top_cost = top_key(costs)
        dates = pickup_dates(orders)

        print("\n=== Big Sky Boards Pre-Order Report ===")
        print("Pickup dates:", dates[0], "to", dates[len(dates) - 1])
        print()
        print("Orders recorded:        ", len(orders))
        print("Boards sold:            ", total_boards)
        print("Total revenue:           $" + str(round(total_revenue, 2)))
        print("Average per order:       $" + str(round(average, 2)))
        print("Top board:              ", top_board.title(), "(" + str(sold[top_board]), "boards)")
        print("Biggest ingredient cost:", top_cost.title(), "($" + str(costs[top_cost]) + ")")
        print("Waste so far:            $" + str(round(waste_cost, 2)), "(" + str(len(waste)), "entries in the waste log)")

        print("\nBoards sold and revenue by board:")
        for board in sold:
            print("  ", board.title() + ":", sold[board], "boards, $" + str(round(revenue[board], 2)))

        print("\nIngredients used and their cost:")
        for item in usage:
            print("  ", item.title() + ":", usage[item], ingredients[item]["unit"] + ", $" + str(costs[item]))


# Draws a bar chart of ingredient cost and a line chart of boards due by pickup date.
# Saves both charts as .png files.
def show_charts(orders, ingredients):
    if len(orders) == 0:
        print("\nNo pre-orders recorded yet, so there is nothing to chart.")
    else:
        costs = ingredient_cost(orders, ingredients)
        items = []
        amounts = []
        for item in costs:
            items.append(item.title())
            amounts.append(costs[item])

        by_date = total_by(orders, "pickup", "qty")
        dates = pickup_dates(orders)
        boards_due = []
        for date in dates:
            boards_due.append(by_date[date])
        date_range = dates[0] + " to " + dates[len(dates) - 1]

        plt.figure()
        plt.bar(items, amounts)
        plt.title("Ingredient Cost Used by Pre-Orders, " + date_range)
        plt.xlabel("Ingredient")
        plt.ylabel("Cost of Ingredients Used ($)")
        plt.tight_layout()
        plt.savefig("ingredient_cost.png")

        plt.figure()
        plt.plot(dates, boards_due, marker="o")
        plt.title("Boards Due for Pickup by Date, " + date_range)
        plt.xlabel("Pickup Date")
        plt.ylabel("Boards Due (count)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("boards_by_date.png")

        print("\nCharts saved as ingredient_cost.png and boards_by_date.png")
        print("Close the chart windows to return to the menu.")
        plt.show()
