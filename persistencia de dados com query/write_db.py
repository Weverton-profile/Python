import sqlite3

conn = sqlite3.connect('escola.db')

cursor = conn.cursor()

# cursor.execute(
#   """
#     INSERT INTO estudantes(nome, idade) VALUES (?, ?)
#   """,
#   ("Joana", 16)
# )

cursor.execute(
  """
    INSERT INTO disciplinas(nome_disciplina, estudante_id) VALUES (?, ?)
  """,
  ("Matemática", 1)
)

conn.commit()
conn.close()