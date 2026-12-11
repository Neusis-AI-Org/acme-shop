# Vendors' code

Code delivered by outside vendors, kept as delivered. Every pull request that changes this folder runs the vendor gate
(`.github/workflows/vendor-gate.yml`), and a high or critical finding blocks the merge.

| Package | Vendor | What it does |
| --- | --- | --- |
| `acme_invoice_export` | Northwind Billing (contract BILL-2026-07) | Customer invoices as CSV for the finance report screen |
