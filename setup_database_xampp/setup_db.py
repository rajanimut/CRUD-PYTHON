import mysql.connector


db = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
)

cursor = db.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS a_kelas_xrpl3")
cursor.execute("USE a_kelas_xrpl3")

cursor.execute("""
CREATE TABLE IF NOT EXISTS siswa (
nis INT AUTO_INCREMENT PRIMARY KEY,
nama_siswa VARCHAR(100),
kelas VARCHAR(20)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS mapel (
id_mapel INT AUTO_INCREMENT PRIMARY KEY,
nama_mapel VARCHAR(100)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS nilai (
id_nilai INT AUTO_INCREMENT PRIMARY KEY,
nis INT,
id_mapel INT,
n_tugas INT,
n_uts INT,
n_uas INT,
na FLOAT,
FOREIGN KEY (nis) REFERENCES siswa(nis),
FOREIGN KEY (id_mapel) REFERENCES mapel(id_mapel)
)
""")
    
print("DONE BANGGG!!!")