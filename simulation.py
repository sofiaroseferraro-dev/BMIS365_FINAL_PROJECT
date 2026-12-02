# simulation.py
# Simulates 30 days of brie orders to answer the business question:
# "At what stock level should we reorder each ingredient so we rarely
# throw out expired product or delay an order?"

import random
import matplotlib.pyplot as plt
import boards

INGREDIENT = "brie"         # the ingredient being tested
DAYS = 30                   # days in one simulated month
MIN_ORDERS = 0              # fewest pre-orders in one day
MAX_ORDERS = 5              # most pre-orders in one day
BOARD_TYPES = ["basic", "medium", "deluxe"]   # each order is one of these, picked at random
START_STOCK = 48            # oz of brie on hand on day 1
ORDER_SIZE = 48             # oz of brie in each supplier delivery
DELIVERY_DAYS = 2           # days for Clark Fork Dairy to deliver after we reorder
SHELF_LIFE = 7              # days brie stays good after it is delivered
TRIALS = 1000               # number of months to simulate for each reorder level
REORDER_LEVELS = [10, 20, 30, 40, 50]   # reorder levels (oz of brie) the owner could choose
MAX_DELAYED = 1             # "good enough" = fewer than 1 delayed order per month on average
COST_PER_OZ = 0.75          # what brie costs Big Sky Boards per oz, used for waste cost


# Adds up how much brie is on hand across all batches.
def stock_on_hand(batches):
    total = 0
    for batch in batches:
        total = total + batch["oz"]
    return total


# Takes brie from the oldest batches first (first in, first out).
def use_stock(batches, amount):
    for batch in batches:
        if amount > 0:
            if batch["oz"] >= amount:
                batch["oz"] = batch["oz"] - amount
                amount = 0
            else:
                amount = amount - batch["oz"]
                batch["oz"] = 0


# Simulates one month at one reorder level.
# Returns a dictionary with the number of delayed orders and the oz of brie wasted.
def simulate_month(reorder_level):
    batches = [{"oz": START_STOCK, "expires": SHELF_LIFE}]
    arrival_day = -1        # -1 means no delivery is on the way
    delayed = 0
    wasted = 0

    for day in range(DAYS):
        # 1. A delivery that was ordered earlier arrives.
        if day == arrival_day:
            batches.append({"oz": ORDER_SIZE, "expires": day + SHELF_LIFE})
            arrival_day = -1

        # 2. Throw out any batch that has expired.
        fresh = []
        for batch in batches:
            if batch["expires"] <= day:
                wasted = wasted + batch["oz"]
            else:
                fresh.append(batch)
        batches = fresh

        # 3. A random number of pre-orders come in, each for a random board.
        orders_today = random.randint(MIN_ORDERS, MAX_ORDERS)
        for order in range(orders_today):
            board = BOARD_TYPES[random.randint(0, len(BOARD_TYPES) - 1)]
            needed = boards.board_recipes[board][INGREDIENT]
            if stock_on_hand(batches) >= needed:
                use_stock(batches, needed)
            else:
                delayed = delayed + 1

        # 4. Reorder when stock falls to the reorder level and nothing is on the way.
        if stock_on_hand(batches) <= reorder_level and arrival_day == -1:
            arrival_day = day + DELIVERY_DAYS

    return {"delayed": delayed, "wasted": wasted}


# Simulates many months at one reorder level.
# Returns the average delayed orders and average oz wasted per month.
def average_month(reorder_level, trials):
    total_delayed = 0
    total_wasted = 0
    for trial in range(trials):
        result = simulate_month(reorder_level)
        total_delayed = total_delayed + result["delayed"]
        total_wasted = total_wasted + result["wasted"]
    return {"delayed": total_delayed / trials, "wasted": total_wasted / trials}


# Tests each reorder level, prints a results table, and recommends one.
def run_simulation():
    delayed_results = []
    wasted_results = []

    print("\nSimulating", TRIALS, "months of brie orders for each reorder level...")
    print("\nReorder at (oz)   Avg delayed orders   Avg oz wasted   Avg waste cost")
    for level in REORDER_LEVELS:
        average = average_month(level, TRIALS)
        delayed_results.append(average["delayed"])
        wasted_results.append(average["wasted"])
        print("  ", level, "              ", round(average["delayed"], 2),
              "              ", round(average["wasted"], 1),
              "         $" + str(round(average["wasted"] * COST_PER_OZ, 2)))

    # Recommend the lowest reorder level with fewer than MAX_DELAYED delayed orders a month.
    # A lower level means less brie sits around and expires.
    recommended = 0
    spot = 0                # position of the recommended level in the results lists
    for i in range(len(REORDER_LEVELS)):
        if delayed_results[i] < MAX_DELAYED and recommended == 0:
            recommended = REORDER_LEVELS[i]
            spot = i

    if recommended == 0:
        print("\nNo reorder level kept delays under", MAX_DELAYED, "a month. Test higher levels.")
    else:
        print("\nRecommendation: reorder brie when stock falls to", recommended, "oz.")
        print("At that level, about", round(delayed_results[spot], 2), "orders a month are delayed and about $" +
              str(round(wasted_results[spot] * COST_PER_OZ, 2)), "of brie is wasted.")

    plt.figure()
    plt.plot(REORDER_LEVELS, delayed_results, marker="o", label="Delayed orders per month")
    plt.plot(REORDER_LEVELS, wasted_results, marker="o", label="Oz of brie wasted per month")
    plt.title("Brie Reorder Level vs. Delayed Orders and Waste (" + str(TRIALS) + " months each)")
    plt.xlabel("Reorder Level (oz of brie on hand)")
    plt.ylabel("Monthly Average (orders or oz)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    print("Chart saved as simulation_results.png. Close the chart window to return to the menu.")
    plt.show()
