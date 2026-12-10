import duckdb

con = duckdb.connect("banco.duckdb")

con.execute("INSTALL excel; LOAD excel;")

con.execute(r"""
    CREATE OR REPLACE TABLE tb_df AS
    SELECT * FROM read_csv('C:\Users\Matsuda\projeto_clima\data\gold\gold__df__\INMET_CO_DF_A001_BRASILIA_01-01-2026_A_30-11-2026.csv', header=True)
""")

print(con.sql("SELECT * FROM tb_df"))

con.close()