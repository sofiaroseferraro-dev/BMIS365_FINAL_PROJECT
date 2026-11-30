# simulation.py
# Simulates 30 days of brie orders to answer the business question:
# "At what stock level should we reorder each ingredient so we rarely
# throw out expired product or delay an order?"

import random
from boards import board_recipes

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
            needed = board_recipes[board][INGREDIENT]
            if stock_on_hand(batches) >= needed:
                use_stock(batches, needed)
            else:
                delayed = delayed + 1

        # 4. Reorder when stock falls to the reorder level and nothing is on the way.
        if stock_on_hand(batches) <= reorder_level and arrival_day == -1:
            arrival_day = day + DELIVERY_DAYS

    return {"delayed": delayed, "wasted": wasted}