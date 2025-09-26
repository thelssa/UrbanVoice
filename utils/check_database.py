import sqlite3
import pandas as pd

DB_PATH = "./db/urbanvoice.db"

def list_tables(conn):
    """Retourne la liste des tables dans la base SQLite"""
    query = "SELECT name FROM sqlite_master WHERE type='table';"
    return [row[0] for row in conn.execute(query).fetchall()]

def preview_table(conn, table_name, n=5):
    """Affiche un aperçu d'une table"""
    df = pd.read_sql(f"SELECT * FROM {table_name} LIMIT {n}", conn)
    print(f"\n--- Table: {table_name} ---")
    print(f"➡️ Nombre de lignes : {pd.read_sql(f'SELECT COUNT(*) as cnt FROM {table_name}', conn)['cnt'][0]}")
    print(f"➡️ Colonnes : {list(df.columns)}")
    print(df)

if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)

    tables = list_tables(conn)
    clean_tables = [t for t in tables if t.endswith("_clean")]

    print("📋 Tables disponibles (nettoyées) :", clean_tables)

    for table in clean_tables:
        preview_table(conn, table, n=5)

    conn.close()
