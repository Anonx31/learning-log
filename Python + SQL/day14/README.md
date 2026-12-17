# Sales Practice Workbook — README

## Purpose

This workbook is an Excel practice file for learning calculated columns, summary formulas, PivotTables, and charts.

## Data Notice

All data in this workbook is fictional **sample data** created for practice. It does not represent real orders, customers, or company performance.

## Workbook Structure

| Sheet | Contents |
|---|---|
| Data | 36 sample sales orders with order details and calculated columns |
| Summary | Formula-driven totals, averages, regional counts, and product summaries |
| Pivots | Reference pivot-style summaries and a column chart |

## Data Columns

| Column | Description |
|---|---|
| Order ID | Unique sample order identifier |
| Date | Order date |
| Region | West, East, North, or South |
| Product | Laptop, Monitor, Keyboard, Mouse, or Headset |
| Quantity | Number of units ordered |
| Unit Price | Price per unit |
| Total | Quantity × Unit Price |
| Size | "Large" if Total is at least $5,000; otherwise "Small" |

## Formulas Used

- Total: `=E2*F2`
- Size: `=IF(G2>=5000,"Large","Small")`
- Total sales: `=SUM(Data!G2:G37)`
- Average order value: `=AVERAGE(Data!G2:G37)`
- Orders per region: `=COUNTIF(Data!$C$2:$C$37,A12)`
- Sales per region: `=SUMIF(Data!$C$2:$C$37,A12,Data!$G$2:$G$37)`
- Highest order: `=MAX(Data!G2:G37)`
- Lowest order: `=MIN(Data!G2:G37)`

## Practice Tasks

1. Recreate the Total and Size formulas.
2. Build the Summary formulas using SUM, AVERAGE, COUNTIF, SUMIF, MAX, and MIN.
3. Create a PivotTable showing total sales by Region.
4. Create a PivotTable showing total sales by Product, with Region as columns.
5. Insert a column chart titled "Total Sales by Region."
6. Freeze the header row, adjust column widths, and confirm the sheet names.

## Notes

- Currency values are formatted in US dollars.
- The workbook uses formulas rather than hard-coded summary values.
- The Pivots sheet includes a reference summary and chart for comparison.