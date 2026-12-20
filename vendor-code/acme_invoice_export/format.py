"""Money is kept in cents; this is the only place it becomes text."""
import csv
import io


def money(cents: int) -> str:
    return f"${cents / 100:,.2f}"


def to_csv(header: list, rows: list) -> str:
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()
