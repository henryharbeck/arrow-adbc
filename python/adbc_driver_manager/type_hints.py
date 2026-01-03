from typing import reveal_type

from adbc_driver_manager.dbapi import connect

uri = "postgresql://postgres:postgres@localhost:5433"

conn = connect(
    driver="/home/henry/development/arrow-adbc/.venv/etc/adbc/drivers/libadbc_driver_postgresql.so",
    db_kwargs={"uri": uri},
)
reveal_type(conn)
print(type(conn))

# cur = conn.cursor()
# cur.execute("CREATE TABLE test_table_schema (a INT, b TEXT)")
# cur.execute("INSERT INTO test_table_schema VALUES (1, 'hello')")
# schema = conn.adbc_get_table_schema("test_table_schema")
# reveal_type(schema)
# print(type(schema))
