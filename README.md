# data-reconciliation-toolkit

SQL + pandas practice project that mirrors a real job task: matching Sales Orders
against customer LPOs (Local Purchase Orders), catching amount mismatches, and
finding orders with no LPO on file (and LPOs with no order raised against them).

All data here is **synthetic** — generated to have the same shape as a real
reconciliation problem (header + line items, intentional mismatches, orphan
records), with no real company, customer, or financial data.

## What's in here

- `practice.db` — SQLite database, 4 tables:
  - `lpo` — LPO header: `lpo_id`, `lpo_number`, `customer_name`, `project_name`, `lpo_date`, `file_type`, `total_amount`
  - `lpo_items` — LPO line items: `lpo_line_id`, `lpo_number`, `item`, `quantity`, `unit_price`, `line_amount`
  - `sales_orders` — Sales Order header: `so_id`, `so_number`, `lpo_number` (FK → `lpo.lpo_number`), `customer_name`, `department`, `order_date`, `status`, `total_amount`
  - `so_items` — Sales Order line items: `so_line_id`, `so_number`, `item`, `quantity`, `unit_price`, `line_amount`
- `lpo.csv`, `lpo_items.csv`, `sales_orders.csv`, `so_items.csv` — same four tables as CSV, for pandas
- `query.py` — SQL + pandas script used to answer each question below
- `week1_questions.md` — the 11 practice questions, in order (joins → reconciliation → grouping → subqueries → window functions)
- `q1_open_orders.csv` — Q1: all open sales orders, highest amount first
- `q2_orders_with_lpo.csv` — Q2: every sales order joined to its LPO's project and customer name
- `q3_amount_mismatch.csv` — Q3: the 15 sales orders whose total doesn't match their linked LPO's total, with the difference

## Why this shape

The data is built the way reconciliation actually works in a manufacturing/trading
company: the **Sales Order carries the LPO number** (it references the customer's
own document), not the other way round. Of 100 sales orders:
- 70 match their LPO exactly (same line items, same total)
- 15 match an LPO but one line item's quantity or price was changed, so the totals disagree
- 15 have no LPO number filed yet
- 10 LPOs are never referenced by any sales order (orphan paperwork)

## Running it

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install pandas
python query.py
```

Edit the `query` string in `query.py` and the `df.to_csv(...)` filename to run a
different question from `week1_questions.md`.
