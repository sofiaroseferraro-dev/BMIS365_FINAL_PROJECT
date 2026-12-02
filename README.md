# Big Sky Boards Ingredient and Pre-Order Manager

## Business Problem

Big Sky Boards is a small catering business that makes fresh, low-priced
charcuterie boards for events. The owner does not track expiration dates on
her meats, cheeses, and fruit, so she throws out spoiled product and often
restocks too late, which delays customer orders. This app tracks ingredients,
expiration dates, pre-orders, and waste in one place.

## Business Question

At what stock level should we reorder brie so we rarely throw out expired
product or delay an order?

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/sofiaroseferraro-dev/BMIS365_FINAL_PROJECT.git
   cd BMIS365_FINAL_PROJECT
   ```

2. Install the library this app uses:

   ```
   pip install matplotlib
   ```

3. Run the app (use `python3` on a Mac):

   ```
   python main.py
   ```

4. Choose an option from the menu. Choose 11 to save and exit.

The CSV files come with sample data, so the report, charts, and simulation work right away.

## Menu Options

1. View ingredients: shows each ingredient's quantity, cost, expiration date, and reorder level, and marks low stock.
2. Add or restock an ingredient: adds stock to an ingredient, or adds a new ingredient after confirming the name.
3. View suppliers: shows who sells each ingredient, the days they are open, and how long delivery takes.
4. View board menu: shows each board's price and the ingredients it uses.
5. Record a pre-order: checks stock, subtracts the ingredients, saves the order, and warns when an ingredient reaches its reorder level.
6. Show expired and low-stock alerts: asks for today's date and lists expired and low ingredients.
7. Remove expired items: asks for today's date, removes expired stock, and records it in the waste log.
8. Pre-order report: shows totals, the average order, the top board, waste cost, and totals by board and ingredient.
9. Charts: draws and saves the ingredient cost chart and the pickup date chart.
10. Run brie reorder simulation: tests 5 reorder levels and recommends one.
11. Save and exit: saves all three CSV files and closes the app.

## Files

- `main.py` - runs the menu
- `inventory.py` - loads, saves, shows, and updates ingredients; shows suppliers and alerts; removes expired items
- `boards.py` - board recipes and prices, the board menu, and recording pre-orders
- `reports.py` - groups the orders, prints the pre-order report, and draws the charts
- `simulation.py` - simulates months of brie orders to test reorder levels
- `ingredients.csv` - each ingredient's cost, quantity, unit, expiration date, and reorder level
- `orders.csv` - pre-orders that have been recorded
- `waste.csv` - expired ingredients that were thrown out, with their cost
- `ingredient_cost.png` - bar chart of the dollar cost of ingredients used by pre-orders
- `boards_by_date.png` - line chart of boards due for pickup on each date
- `simulation_results.png` - line chart of delayed orders and brie wasted at each reorder level
- `.gitignore` - keeps files that don't belong in the project out of GitHub

## Charts

![Ingredient cost used by pre-orders](ingredient_cost.png)

Brie costs more in total than any other ingredient on the boards, so getting its
reorder level right saves the most money. That is why the simulation tests brie.

![Boards due for pickup by date](boards_by_date.png)

Saturdays are the busiest pickup days every week, so ingredients should be
restocked by Thursday to be ready for the weekend.

## Simulation

**Question:** At what stock level should we reorder brie so we rarely throw out
expired product or delay an order?

**How it works:** Each day, a random number of pre-orders (0 to 5) come in, and
each one is a random board (basic, medium, or deluxe), which uses 2, 4, or 6 oz
of brie. When brie falls to the reorder level, 48 oz is ordered from Clark Fork
Dairy and arrives 2 days later. Each delivery expires 7 days after it arrives,
and the oldest brie is used first. I simulated 1,000 months for reorder levels
of 10, 20, 30, 40, and 50 oz and counted delayed orders (not enough brie) and
ounces of brie thrown out because they expired.

![Simulation results](simulation_results.png)

**Recommendation:** Reorder brie when stock falls to 40 oz. That is the lowest
level with fewer than 1 delayed order a month (about 0.35), and it wastes about
33 oz (about $25) a month. Reordering at 30 oz saves about $10 a month in waste
but delays about 1 order a month. Since a late board for an event can lose a
customer, the extra $10 is worth it. Going to 50 oz almost never delays an
order but wastes about $37 a month.

**Assumption:** Every day is equally busy. In real life, Saturdays are the
busiest pickup days (see the pickup date chart), so the owner may need a higher
reorder level before weekends.

## Author

Sofia Ferraro
