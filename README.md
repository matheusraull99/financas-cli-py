# Finanças CLI

> 🟡 Pleno — Controle financeiro pessoal com SQLite — receitas, despesas e resumo

## Diagrama

```mermaid
flowchart TD
    A([Menu]) --> B{Opção}
    B -->|Receita/Despesa| C[Inserir lançamento]
    C --> D[(financas.db)]
    B -->|Extrato| E[SELECT últimos 20]
    E --> D
    B -->|Resumo| F[SUM por tipo e categoria]
    F --> D
    D --> G[Exibir tabela]
```

## Tecnologias

- Python 3.11+
- SQLite (stdlib)
- tabulate

## Como usar

```bash
pip install -r requirements.txt
python main.py
```

## Estrutura

```
financas-cli-py/
├── main.py
├── database.py
└── requirements.txt
```
