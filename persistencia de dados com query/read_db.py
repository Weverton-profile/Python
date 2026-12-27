import sqlite3

conn = sqlite3.connect('escola.db')

cursor = conn.cursor()

cursor.execute(
  """
    SELECT * FROM estudantes
  """
)

estudantes = cursor.fetchall()
conn.commit()
conn.close()

for estudante in estudantes:
  print(estudante)