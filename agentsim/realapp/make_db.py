"""Run 47: a small SQLite database for the real-app test (Datasette, an open-source data browser, served locally).

Usage: python agentsim/realapp/make_db.py runs/realapp/data.db
"""
import random
import sqlite3
import sys
from pathlib import Path

r = random.Random(47)
out = Path(sys.argv[1])
out.parent.mkdir(parents=True, exist_ok=True)
out.unlink(missing_ok=True)
db = sqlite3.connect(out)
db.execute("create table staff (id integer primary key, name text, team text, city text)")
names = ["Ada", "Linus", "Grace", "Alan", "Mia", "Ravi", "Sofia", "Ken", "Chen", "Eli", "Dev", "Ana"]
teams, cities = ["Sales", "Support", "Warehouse", "Finance"], ["Lisbon", "Oslo", "Pune", "Austin", "Lagos"]
db.executemany("insert into staff values (?,?,?,?)", [(i + 1, n, r.choice(teams), r.choice(cities)) for i, n in enumerate(names)])
db.execute("create table products (id integer primary key, name text, category text, price real, stock integer)")
prods = ["Paper box", "Blue pens", "Stapler", "Sticky notes", "Desk lamp", "Monitor arm", "Keyboard", "Mouse", "Headset",
         "Notebook", "Whiteboard", "Markers", "Chair mat", "Cable kit", "Webcam", "Folder set"]
db.executemany("insert into products values (?,?,?,?,?)", [(i + 1, p, r.choice(["Office", "Tech", "Furniture"]),
               round(r.uniform(2, 300), 2), r.randint(0, 500)) for i, p in enumerate(prods)])
db.execute("create table orders (id integer primary key, customer text, product_id integer references products(id), "
           "staff_id integer references staff(id), status text, quantity integer, city text, day text)")
db.executemany("insert into orders values (?,?,?,?,?,?,?,?)", [(1000 + i, r.choice(names) + " " + r.choice("BCDFGHJKLMNPRST") + ".",
               r.randint(1, len(prods)), r.randint(1, len(names)), r.choice(["Pending", "Packed", "Shipped", "Late"]),
               r.randint(1, 9), r.choice(cities), f"2026-{r.randint(1, 12):02d}-{r.randint(1, 28):02d}") for i in range(240)])
db.commit()
print("wrote", out)
