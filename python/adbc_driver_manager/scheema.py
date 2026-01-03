import polars as pl

from adbc_driver_sqlite.dbapi import connect

print(pl.__version__)

conn = connect()
cur = conn.cursor()
cur.execute("CREATE TABLE test_table_schema (a INT, b STRING)")
cur.execute("INSERT INTO test_table_schema VALUES (1, 'hello')")
schema = conn.adbc_get_table_schema("test_table_schema")
print(schema, type(schema), sep="\n")

# f = pl.read_database("SELECT * FROM test_table_schema", conn)
# print(f)
