import psycopg2

conn = None

try:
    conn = psycopg2.connect(
        host="localhost", database="steam_games", user="postgres", password="a12345678"
    )

    with open("./database/create_db.sql", "r") as f:
        script_sql = f.read()

    cursor = conn.cursor()
    cursor.execute(script_sql)

    conn.commit()
    print("Tabela criada com sucesso!")

except Exception as error:
    print(f"Erro ao conectar ao banco de dados: {error}")

finally:
    if conn:
        cursor.close()
        conn.close()
        print("Conexão finalizada")
