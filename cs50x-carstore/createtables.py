# Imports brand, model and year from CSV into a SQLite database

import cs50
import csv

# Create database
open("carstore.db", "w").close()
db = cs50.SQL("sqlite:///carstore.db")

# Create tables
db.execute("CREATE TABLE brands (id INTEGER, make TEXT NOT NULL, PRIMARY KEY(id))")
db.execute(
    "CREATE TABLE models (model_id INTEGER NOT NULL, brand_id INTEGER NOT NULL, model TEXT NOT NULL, year YEAR NOT NULL, PRIMARY KEY(model_id), FOREIGN KEY(brand_id) REFERENCES brands(id))"
)

# Open CSV file
with open("carinfos.csv", "r") as file:

    # Create DictReader
    reader = csv.DictReader(file)

    # Iterate over CSV file
    for row in reader:

        # Canoncalize title
        make = row["Make"]
        model = row["Model"]

        # Test if make already in brands table
        test = db.execute("SELECT make FROM brands")

        if not any(d["make"] == make for d in test):
            # does not exist
            brand_id = db.execute("INSERT INTO brands (make) VALUES(?)", make)

        # Insert model, year
        for car in row["Years"].split(", "):

            db.execute(
                "INSERT INTO models (year, model, brand_id) VALUES(?, ?, ?)",
                car,
                model,
                brand_id,
            )
