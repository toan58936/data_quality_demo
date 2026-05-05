from pathlib import Path
import duckdb

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "orders.csv"
db_path = BASE_DIR / "data" / "orders.duckdb"

conn = duckdb.connect(str(db_path))

conn.execute("DROP TABLE IF EXISTS orders")

conn.execute(
    f"""
    CREATE TABLE orders AS
    SELECT *
    FROM read_csv_auto('{csv_path.as_posix()}')
    """
)

row_count = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
print(f"Created table orders with {row_count} rows in {db_path}")

conn.close()