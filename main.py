import sqlite3

connection = sqlite3.connect('AnimalKingdom.sq3', 5)
cur = connection.cursor()

try:
    cur.execute("CREATE TABLE Animals (ID INTEGER PRIMARY KEY, Name TEXT, Type TEXT);")
except:
    cur.execute("DROP TABLE Animals")
    cur.execute("CREATE TABLE Animals (ID INTEGER PRIMARY KEY, Name TEXT, Type TEXT);")

cur.execute("INSERT INTO Animals (Name, Type) VALUES "
            "('Лев', 'Ссавець'), "
            "('Крокодил', 'Плазун'), "
            "('Орел', 'Птах'), "
            "('Морська черепаха', 'Плазун'), "
            "('Мавпа', 'Ссавець');")
connection.commit()

cur.execute("UPDATE Animals SET Name='Сокіл' WHERE Name='Орел'")
connection.commit()

cur.execute("SELECT ID, Name, Type FROM Animals WHERE Type='Ссавець'")
res = cur.fetchall()
print(res)

cur.execute("SELECT ID, Name, Type FROM Animals")
res_all = cur.fetchall()
print(res_all)

connection.close()
