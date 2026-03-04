import pandas as pd
import sqlite3

# Configurações de arquivos
file_path = 'livros_lidos.csv'
db_name = 'leituras.db'

def migrar_csv_para_sqlite():
    try:
        # Carregar o CSV
        df = pd.read_csv(file_path)
        
        # Conecta ao Banco de Dados (cria o arquivo se não existir)
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # Cria a tabela com o schema específico
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS "livros" (
          "title" TEXT,
          "author" TEXT,
          "my_rating" INT,
          "number_of_pages" INT,
          "date_read" TIMESTAMP,
          "read" TEXT,
          "read_count" INT,
          "my_review" TEXT
        );
        ''')

        # Migrar os dados
        # 'append' adiciona os dados à tabela existente
        # 'index=False' evita que o índice do pandas vire uma coluna no SQL
        df.to_sql('livros', conn, if_exists='append', index=False)

        conn.commit()
        print(f"Sucesso! Dados de '{file_path}' migrados para '{db_name}'.")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
    
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    migrar_csv_para_sqlite()