import sqlite3
import os
import sys
import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "database", "leituras.db")

AJUDA = """
══════════════════════════════════════════════════════════
📖 LIVROS LIDOS
══════════════════════════════════════════════════════════

Comandos disponíveis:

  novo  
  lidos [ano]      
  top10             
  search <termo>                
  ajuda    
  sair  

══════════════════════════════════════════════════════════
"""


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def formatar_livro(row, i=None):
    prefix = f"{i:>3}. " if i is not None else "  - "
    titulo = row["title"] or "(sem título)"
    autor = row["author"] or "(autor desconhecido)"
    nota = row["my_rating"] if row["my_rating"] is not None else "—"
    paginas = row["number_of_pages"] if row["number_of_pages"] else "—"
    data = "—" 
    if row["date_read"]: # Mostra a data em formato MM-AAAA
        try:
            d = datetime.date.fromisoformat(str(row["date_read"])[:10])
            data = d.strftime("%m-%Y")
        except ValueError:
            data = str(row["date_read"])[:10]

    linha = f"{prefix}{titulo}"
    detalhes = f"       Autor: {autor} | Nota: {nota}/10 | Páginas: {paginas} | Lido em: {data}\n"
    return linha + "\n" + detalhes


def cmd_lidos(ano=None):
    conn = get_connection()
    cur = conn.cursor()

    if ano:
        cur.execute(
            """
            SELECT * FROM livros
            WHERE strftime('%Y', date_read) = ?
            ORDER BY date_read ASC
            """,
            (str(ano),),
        )
        cabecalho = f"\n📖  Livros lidos em {ano}:\n"
    else:
        cur.execute("SELECT * FROM livros ORDER BY date_read ASC")
        cabecalho = "\n📖  Todos os livros lidos:\n"

    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("\n  Nenhum livro encontrado.\n")
        return

    print(cabecalho)
    print("  " + "─" * 80)
    for i, row in enumerate(rows, start=1):
        print(formatar_livro(row, i))
    print("  " + "─" * 80)
    total_paginas = sum(row["number_of_pages"] or 0 for row in rows)
    print(f"\n  Total: {len(rows)} livros ou {total_paginas} páginas\n")


def cmd_top10():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM livros WHERE my_rating = 10 ORDER BY date_read ASC"
    )
    rows = cur.fetchall()
    conn.close()

    print("\n⭐  Livros com nota 10:\n")
    print("  " + "─" * 80)

    if not rows:
        print("  Nenhum livro com nota 10 encontrado.\n")
        return

    for i, row in enumerate(rows, start=1):
        print(formatar_livro(row, i))

    print("  " + "─" * 80)
    total_paginas = sum(row["number_of_pages"] or 0 for row in rows)
    print(f"\n  Total: {len(rows)} livros ou {total_paginas} páginas\n")


def cmd_search(termo):
    if not termo:
        print("\n  ⚠️  Informe um termo para busca. Ex: /search Linux\n")
        return

    conn = get_connection()
    cur = conn.cursor()
    like = f"%{termo}%"
    cur.execute(
        """
        SELECT * FROM livros
        WHERE title LIKE ? OR author LIKE ? OR my_review LIKE ?
        ORDER BY date_read ASC
        """,
        (like, like, like),
    )
    rows = cur.fetchall()
    conn.close()

    print(f"\n🔍  Resultados para '{termo}':\n")
    print("  " + "─" * 80)

    if not rows:
        print("  Nenhum livro encontrado.\n")
        return

    for i, row in enumerate(rows, start=1):
        print(formatar_livro(row, i))

    print("  " + "─" * 80)
    total_paginas = sum(row["number_of_pages"] or 0 for row in rows)
    print(f"\n  Total: {len(rows)} resultado(s) ou {total_paginas} páginas\n")


def cmd_novo():
    print("\n📝  Adicionar novo livro:\n")

    titulo = input("  Nome do livro : ").strip()
    if not titulo:
        print("\n  ❌  O título não pode ser vazio.\n")
        return

    autor = input("  Autor         : ").strip() or None

    paginas_str = input("  Nº de páginas : ").strip()
    paginas = None
    if paginas_str:
        try:
            paginas = int(paginas_str)
        except ValueError:
            print("\n  ⚠️  Número de páginas inválido, será salvo como vazio.\n")

    nota_str = input("  Nota (0-10)   : ").strip()
    nota = None
    if nota_str:
        try:
            nota = float(nota_str)
        except ValueError:
            print("\n  ⚠️  Nota inválida, será salva como vazia.\n")

    comentario = input("  Comentário    : ").strip() or None

    data_hoje = datetime.date.today().isoformat()

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO livros (title, author, number_of_pages, my_rating, my_review, date_read)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (titulo, autor, paginas, nota, comentario, data_hoje),
    )
    conn.commit()
    conn.close()

    data_msg = datetime.date.today().strftime("%m-%Y")
    print(f"\n  ✅  Livro '{titulo}' adicionado com sucesso! \n")


def processar_comando(entrada):
    partes = entrada.strip().split(maxsplit=1)
    if not partes:
        return

    cmd = partes[0].lower()
    args = partes[1].strip() if len(partes) > 1 else ""

    if cmd == "lidos":
        cmd_lidos(ano=args if args else None)
    elif cmd == "top10":
        cmd_top10()
    elif cmd == "search":
        cmd_search(args)
    elif cmd == "novo":
        cmd_novo()
    elif cmd in ("ajuda", "help"):
        print(AJUDA)
    elif cmd == "sair":
        print("\n Agora vá ler um livro! Até mais! 👍 \n")
        sys.exit(0)
    else:
        print(f"\n  ❌  Comando desconhecido: '{cmd}'. Digite /ajuda para ver os comandos.\n")


def main():
    print(AJUDA)

    while True:
        try:
            entrada = input("» ").strip()
            if not entrada:
                continue
            processar_comando(entrada)
        except (KeyboardInterrupt, EOFError):
            print("\n\n Até logo! \n")
            sys.exit(0)


if __name__ == "__main__":
    main()
