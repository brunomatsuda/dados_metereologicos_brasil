import duckdb
from src.config.path import GOLD_PATH


con = duckdb.connect("banco.duckdb")

con.execute("INSTALL excel; LOAD excel;")

con.execute("""
    CREATE OR REPLACE TABLE tb_df AS
    SELECT * FROM read_csv(?, header=True)
""", [str(GOLD_PATH)])

print(con.sql("SELECT * FROM tb_df"))

con.close()