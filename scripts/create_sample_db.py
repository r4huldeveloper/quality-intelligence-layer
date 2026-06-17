"""Create frozen sample_enterprise.sqlite for Text-to-SQL evaluation."""

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / 'data' / 'db_snapshots' / 'sample_enterprise.sqlite'
SNAPSHOT_ID = 'sample_enterprise_v2026-06-12'

CUSTOMERS = [
    (1, 'Acme Corp', 'US', 'enterprise'),
    (2, 'Beta Ltd', 'UK', 'mid_market'),
    (3, 'Gamma Inc', 'US', 'enterprise'),
    (4, 'Delta GmbH', 'DE', 'mid_market'),
    (5, 'Epsilon SA', 'FR', 'smb'),
    (6, 'Zeta LLC', 'US', 'smb'),
    (7, 'Eta Co', 'UK', 'enterprise'),
    (8, 'Theta AB', 'SE', 'mid_market'),
]

ORDERS = [
    (101, 1, 1200.50, '2024-03-15', 'paid'),
    (102, 1, 800.00, '2024-06-20', 'paid'),
    (103, 2, 450.25, '2024-01-10', 'paid'),
    (104, 2, 300.00, '2024-08-05', 'pending'),
    (105, 3, 2200.00, '2024-02-28', 'paid'),
    (106, 3, 1500.75, '2024-11-12', 'paid'),
    (107, 4, 99.99, '2024-04-01', 'paid'),
    (108, 4, 150.00, '2023-12-15', 'paid'),
    (109, 5, 75.50, '2024-07-22', 'cancelled'),
    (110, 5, 200.00, '2024-09-30', 'paid'),
    (111, 6, 500.00, '2024-05-18', 'paid'),
    (112, 6, 0.00, '2024-10-01', None),
    (113, 7, 1800.00, '2024-03-03', 'paid'),
    (114, 7, 950.25, '2024-12-01', 'paid'),
    (115, 8, 640.00, '2024-06-06', 'paid'),
    (116, 1, 400.00, '2023-08-10', 'paid'),
    (117, 2, 275.00, '2025-01-05', 'paid'),
    (118, 3, 1100.00, '2024-04-14', 'cancelled'),
    (119, 4, None, '2024-02-02', None),
    (120, 8, 320.50, '2024-08-20', 'pending'),
]


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
            CREATE TABLE customers (
                customer_id INTEGER PRIMARY KEY,
                customer_name TEXT NOT NULL,
                country TEXT NOT NULL,
                segment TEXT NOT NULL
            )
        ''')
        conn.execute('''
            CREATE TABLE orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                amount REAL,
                order_date TEXT NOT NULL,
                status TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        ''')
        conn.executemany(
            'INSERT INTO customers VALUES (?, ?, ?, ?)',
            CUSTOMERS,
        )
        conn.executemany(
            'INSERT INTO orders VALUES (?, ?, ?, ?, ?)',
            ORDERS,
        )
        conn.execute('''
            CREATE TABLE snapshot_meta (
                snapshot_id TEXT PRIMARY KEY,
                created_on TEXT NOT NULL,
                description TEXT
            )
        ''')
        conn.execute(
            'INSERT INTO snapshot_meta VALUES (?, ?, ?)',
            (SNAPSHOT_ID, '2026-06-12', 'Frozen enterprise sample for Text-to-SQL eval'),
        )
        conn.commit()

    print(f'Created {DB_PATH}')
    print(f'snapshot_id: {SNAPSHOT_ID}')


if __name__ == '__main__':
    main()
