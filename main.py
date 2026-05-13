from database import connect
from tabulate import tabulate
from datetime import datetime

def add(conn, tipo, desc, valor, cat="Outros"):
    conn.execute("INSERT INTO lancamentos (tipo,descricao,valor,categoria) VALUES (?,?,?,?)",(tipo,desc,valor,cat))
    conn.commit(); print(f"✓ {tipo.capitalize()} de R${valor:.2f} registrada")

def extrato(conn):
    rows = conn.execute("SELECT tipo,descricao,categoria,valor,data FROM lancamentos ORDER BY data DESC LIMIT 20").fetchall()
    print(tabulate([dict(r) for r in rows],headers="keys",tablefmt="rounded_outline"))

def resumo(conn):
    r = conn.execute("SELECT tipo,SUM(valor) as total FROM lancamentos GROUP BY tipo").fetchall()
    rec = next((x["total"] for x in r if x["tipo"]=="receita"),0)
    des = next((x["total"] for x in r if x["tipo"]=="despesa"),0)
    print(f"\nReceitas: R$ {rec:,.2f}\nDespesas: R$ {des:,.2f}\nSaldo:    R$ {rec-des:,.2f}")
    print("\nPor categoria:")
    cats = conn.execute("SELECT categoria,tipo,SUM(valor) t FROM lancamentos GROUP BY categoria,tipo ORDER BY t DESC").fetchall()
    print(tabulate([dict(c) for c in cats],headers="keys",tablefmt="simple"))

def menu():
    conn = connect()
    while True:
        print("\n[1]Receita [2]Despesa [3]Extrato [4]Resumo [5]Sair")
        op = input("> ")
        if op in ("1","2"):
            tipo = "receita" if op=="1" else "despesa"
            desc = input("Descrição: ")
            try: val = float(input("Valor: R$ "))
            except ValueError: continue
            cat = input("Categoria [Outros]: ") or "Outros"
            add(conn,tipo,desc,val,cat)
        elif op=="3": extrato(conn)
        elif op=="4": resumo(conn)
        elif op=="5": break

if __name__ == "__main__":
    menu()
