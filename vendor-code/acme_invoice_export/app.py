"""Invoices for one customer, as CSV, served to the report screen."""
import sqlite3

from flask import Flask, Response, request

from .format import money, to_csv

COLUMNS = ["id", "customer", "issued", "total_cents"]
app = Flask(__name__)
db = sqlite3.connect("invoices.db", check_same_thread=False)


@app.route("/customers/<int:customer_id>/invoices.csv")
def invoices_csv(customer_id: int):
    sort = request.args.get("sort", "issued")  # the report screen's sort dropdown, straight from the query string
    cur = db.cursor()
    cur.execute(f"SELECT id, customer, issued, total_cents FROM invoices WHERE customer_id = {int(customer_id)} ORDER BY {sort}")
    rows = [[r[0], r[1], r[2], money(r[3])] for r in cur.fetchall()]
    return Response(to_csv(COLUMNS, rows), mimetype="text/csv")
