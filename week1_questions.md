# Week 1 — SQL Practice on Your Own LPO/Sales Order Data

Files (all in this zip):
- `practice.db` — SQLite database with four tables: `lpo`, `lpo_items`, `sales_orders`, `so_items`
- `lpo.csv`, `lpo_items.csv`, `sales_orders.csv`, `so_items.csv` — same data as plain CSV, for pandas/Power BI
- Open the db with `sqlite3 practice.db`, DB Browser for SQLite, or VS Code's SQLite Viewer extension

## How the four tables relate (matches your real job)

Every LPO and every Sales Order has a **header** (the summary: customer, date, total amount) and
**line items** (the actual items on it — an LPO or SO is rarely just one item).

- `lpo` (95 rows) — header: `lpo_id`, `lpo_number`, `customer_name`, `project_name`, `lpo_date`,
  `file_type`, `total_amount`.
- `lpo_items` (371 rows) — lines: `lpo_line_id`, `lpo_number`, `item`, `quantity`, `unit_price`,
  `line_amount` (= `quantity * unit_price`). Each LPO has 1 to 6 line items.
- `sales_orders` (100 rows) — header: `so_id`, `so_number`, **`lpo_number`** (the link back to
  the LPO — this is the real-world direction, the SO references the LPO, not the reverse),
  `customer_name`, `department`, `order_date`, `status`, `total_amount`.
- `so_items` (376 rows) — lines: `so_line_id`, `so_number`, `item`, `quantity`, `unit_price`,
  `line_amount`. Each SO has 1 to 6 line items.

So there are **two levels of reconciliation**, exactly like the real job:
1. **Header level**: does `sales_orders.total_amount` match `lpo.total_amount` for the linked `lpo_number`?
2. **Line level**: if the header totals don't match, which exact item/quantity/price on the SO
   doesn't match the LPO's line? (This is where "quantity ghalat hai ya price ghalat hai" gets answered.)

The data is built to behave like your real problem:
- 70 sales orders copy their LPO's line items exactly → header totals match.
- 15 sales orders copy their LPO's line items, but **one line's quantity or unit price was changed**
  → header totals differ, and there's exactly one line item responsible.
- 15 sales orders have `lpo_number = NULL` and their own independent line items — nothing filed yet.
- 10 LPOs are never referenced by any sales order — orphan LPOs.

Do these in order, one or two a day. Don't rush to the end.

## Day 1–2: Joins & filtering (headers only)
1. List all sales orders with status `Open`, ordered by `total_amount` descending.
2. List every sales order together with its linked LPO's `project_name` and `customer_name`
   (`JOIN sales_orders to lpo ON sales_orders.lpo_number = lpo.lpo_number`). Show `so_number`,
   `lpo_number`, `project_name`.

## Day 3: Header-level reconciliation
3. Find every sales order where `total_amount` does **not** match its linked LPO's `total_amount`.
   Show `so_number`, `lpo_number`, the SO total, the LPO total, and the difference. (Expect ~15 rows.)
4. Find every sales order with no LPO number at all (`lpo_number IS NULL`). (Expect ~15 rows.)
5. Find every LPO that no sales order references at all (orphan LPOs). (Expect ~10 rows.)

## Day 4: Line-item level — find exactly what's wrong
6. For one mismatched `so_number` from Q3, pull its `so_items` and the matching LPO's `lpo_items`
   side by side (two separate queries are fine for now) and find which single line has a different
   `quantity` or `unit_price`.
7. Write one query that does this for *every* mismatched order at once: join `so_items` to
   `lpo_items` on matching `lpo_number` (via `sales_orders`) **and** matching `item` name, then
   filter to rows where `quantity` or `unit_price` differs between the two. This is the real
   "which line caused the discrepancy" report.

## Day 5: Grouping & subqueries
8. For each `department`, count sales orders and sum `total_amount`.
9. List all sales orders whose `total_amount` is above the average `total_amount` of all sales orders.
10. Which single `item` (by name) appears most often across all `lpo_items`? (Hint: `GROUP BY item`, `COUNT(*)`, `ORDER BY` descending.)

## Day 6–7: Window functions (the one your interviewers will ask about)
11. For each customer, rank their sales orders from highest to lowest `total_amount` using
    `RANK() OVER (PARTITION BY customer_name ORDER BY total_amount DESC)`. Pull out just their
    #1 (biggest) order per customer.

---

**Rule while doing these:** write your own query, run it, and sanity-check the row count by eye —
Q3 should land near 15 rows, Q4 near 15, Q5 near 10, Q7 near 15 (one row per bad line). If your
count is way off, the join or the condition is wrong, not the data.

Stuck on a specific question? Bring me that exact query and what it returned, and we'll fix it together.
