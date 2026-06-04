import sqlite3

import pandas
database = "database.sqlite"

conn = sqlite3.connect(database)
print("Established connection to database")

import pandas as pd
tables = pd.read_sql("""SELECT *
                     FROM  sqlite_master
                     WHERE type = 'table';""",conn)  
print(tables)