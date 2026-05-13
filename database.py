import sqlite3
DB = "financas.db"
def connect():
    conn = sqlite3.connect(DB); conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS lancamentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT NOT NULL CHECK(tipo IN('receita','despesa')),
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        categoria TEXT DEFAULT 'Outros',
        data TEXT DEFAULT (date('now'))
    )"""); conn.commit(); return conn
