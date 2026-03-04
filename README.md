# 📚 Livros Lidos

Um gerenciador simples em linha de comando (CLI) para registrar e consultar suas leituras literárias, utilizando Python e SQLite3.

## Funcionalidades

- **Registrar Nova Leitura:** Adiciona um novo livro informando título, autor, número de páginas, nota e comentário. A data é salva automaticamente com o dia de hoje.
- **Listar Lidos:** Veja todos os livros lidos, ou filtre por um ano específico (ex: `lidos 2024`).
- **Top 10:** Exibe os melhores livros com nota 10.
- **Busca:** Pesquise por termos no título, autor ou comentários das suas leituras.
- **Estatísticas Rápidas:** Total de livros e páginas lidas exibidos em cada listagem.

## Tecnologias Utilizadas

- **Python 3** (Lógica principal)
- **SQLite3** (Armazenamento de dados local)
- **Standard Library** (os, sys, sqlite3, datetime, pandas)

## Instalação e Configuração

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/rubenslpdev/livros_lidos.git
   cd livros_lidos
   ```

2. **Crie e ative um ambiente virtual (Venv):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # No Windows use: .venv\Scripts\activate
   ```

3. **Instale as dependências (se houver):**
   ```bash
   pip install -r requirements.txt
   ```

## Como Usar

Para iniciar o programa, execute o arquivo `main.py`:

```bash
python main.py
```

### Comandos Disponíveis:

- `novo`: Inicia o prompt interativo para adicionar um livro.
- `lidos [ano]`: Lista os livros lidos (ex: `lidos` ou `lidos 2023`).
- `top10`: Mostra seus livros nota 10.
- `search <termo>`: Busca pelo nome, autor ou texto do comentário.
- `ajuda`: Mostra o menu de comandos.
- `sair`: Encerra o programa.

## Estrutura do Projeto

- `main.py`: Arquivo principal contendo a interface CLI e lógica de comandos.
- `database/`: Pasta contendo o banco de dados SQLite (`leituras.db`).
- `scripts/`: Script de migração de dados do CSV para o banco de dados.



