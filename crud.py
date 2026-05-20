import mysql.connector
import os

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="a_kelas_xrpl3"
)

#SISWAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
def insert_siswa(db):
    nama_siswa = input("Masukkan nama : ")
    kelas = input("Masukkan kelas : ")
    nis = input("Masukkan nis : ")

    val = (nama_siswa,kelas,nis)
    cursor = db.cursor() 
    sql = "INSERT INTO siswa (nama_siswa, kelas, nis) VALUES (%s,%s,%s)"
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil disimpan"
        .format(cursor.rowcount))

def show_data_siswa(db):
    cursor = db.cursor()
    sql = "SELECT * FROM siswa"
    cursor.execute(sql)
    results = cursor.fetchall()

    if cursor.rowcount < 0:
        print("Data tidak ditemukan")
    else:
        for data in results:
            print(data)

def update_data_siswa(db):
    cursor = db.cursor()
    show_data_siswa(db)
    nama_siswa = input("Pilih nama siswa : ")
    nama = input("Masukkan nama baru : ")
    kelas = input("Masukkan kelas baru : ")
    nis_baru = input("Masukkan nis baru : ")

    sql = "UPDATE siswa SET nama_siswa=%s, kelas=%s, nis=%s WHERE nama_siswa=%s"
    val = (nama,kelas,nis_baru,nama_siswa)
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil diubah".format(cursor.rowcount))

def delete_data_siswa(db):
    cursor = db.cursor()
    show_data_siswa(db)
    nama_siswa = input("Pilih nama siswa : ")

    sql = "DELETE FROM siswa WHERE nama_siswa=%s"
    val = (nama_siswa,)
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil dihapus".format(cursor.rowcount))

def menu_siswa(db):
    while True:
        print("\n=== MENU DATA SISWA ===")
        print("1. Tambahkan Data Siswa")
        print("2. Tampilkan Data Siswa")
        print("3. Perbarui Data Siswa")
        print("4. Hapus Data Siswa")
        print("0. Keluar")

        pilihan = input("Pilih menu : ")
        os.system("cls")
        if pilihan == "1":
            insert_siswa(db) 
        elif pilihan == "2":
            show_data_siswa(db)
        elif pilihan == "3":
            update_data_siswa(db)
        elif pilihan == "4":
            delete_data_siswa(db)
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")

#MAPELLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL
def insert_mapel(db):
    nama_mapel = input("Masukkan nama mapel : ")
    id_mapel = input("Masukkan id mapel : ")

    val = (nama_mapel,id_mapel)
    cursor = db.cursor() 
    sql = "INSERT INTO mapel (nama_mapel, id_mapel) VALUES (%s,%s)"
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil disimpan".format(cursor.rowcount))

def show_data_mapel(db):
    cursor = db.cursor()
    sql = "SELECT * FROM mapel"
    cursor.execute(sql)
    results = cursor.fetchall()

    if cursor.rowcount < 0:
        print("Data tidak ditemukan")
    else:
        for data in results:
            print(data)

def update_data_mapel(db):
    cursor = db.cursor()
    show_data_mapel(db)
    nama_mapel = input("Pilih nama mapel : ")
    nama = input("Masukkan nama baru : ")
    id_mapel = input("Masukkan id mapel baru : ")

    sql = "UPDATE mapel SET nama_mapel=%s, id_mapel=%s WHERE nama_mapel=%s"
    val = (nama,id_mapel,nama_mapel)
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil diubah".format(cursor.rowcount))

def delete_mapel(db):
    cursor = db.cursor()
    show_data_mapel(db)
    nama_mapel = input("Pilih nama mapel : ")

    sql = "DELETE FROM mapel WHERE nama_mapel=%s"
    val = (nama_mapel,)
    cursor.execute(sql,val)
    db.commit()
    print("{} data berhasil dihapus".format(cursor.rowcount))

def menu_mapel(db):
    while True:
        print("\n=== MENU DATA MAPEL ===")
        print("1. Tambahkan Data Mapel")
        print("2. Tampilkan Data Mapel")
        print("3. Perbarui Data Mapel")
        print("4. Hapus Data Mapel")
        print("0. Keluar")

        pilihan = input("Pilih menu : ")
        os.system("cls")
        if pilihan == "1":
            insert_mapel(db) 
        elif pilihan == "2":
            show_data_mapel(db)
        elif pilihan == "3":
            update_data_mapel(db)
        elif pilihan == "4":
            delete_mapel(db)
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")

#NILAIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII
def execute_query(sql, params=(), fetch=False):
    cursor = db.cursor()
    cursor.execute(sql, params)

    if fetch:
        result = cursor.fetchall()
        cursor.close()
        return result

    db.commit()
    affected = cursor.rowcount
    cursor.close()
    return affected

def insert_nilai():
    print("\n=== Tambah Data Nilai ===")

    try:
        nis = input("Masukkan NIS : ")
        id_mapel = input("Masukkan id Mapel : ")

        cek_siswa = execute_query(
            "SELECT * FROM siswa WHERE nis=%s",
            (nis,),
            fetch=True
        )

        if not cek_siswa:
            print("Data siswa tidak ditemukan!")
            return

        cek_mapel = execute_query(
            "SELECT * FROM mapel WHERE id_mapel=%s",
            (id_mapel,),
            fetch=True
        )

        if not cek_mapel:
            print("Data mapel tidak ditemukan!")
            return

        # INPUT NILAI
        id_nilai = int(input("Masukkan id nilai : "))
        n_tugas = int(input("Masukkan Nilai Tugas : "))
        n_uts = int(input("Masukkan Nilai UTS : "))
        n_uas = int(input("Masukkan Nilai UAS : "))

        # Rata-rata
        na = round((n_tugas + n_uts + n_uas) / 3, 2)

        sql = """INSERT INTO nilai 
                (id_nilai, nis, id_mapel, n_tugas, n_uts, n_uas, na) 
                VALUES (%s, %s, %s, %s, %s, %s, %s)"""

        execute_query(sql, (id_nilai, nis, id_mapel, n_tugas, n_uts, n_uas, na))

        print("Data nilai berhasil ditambahkan!")

    except ValueError:
        print("Nilai harus berupa angka!")
    except mysql.connector.Error as err:
        print("Gagal menyimpan data:", err)

def show_nilai():
    print("\n=== Daftar Data Nilai ===")

    sql = """
    SELECT id_nilai, nis, id_mapel, n_tugas, n_uts, n_uas, na 
    FROM nilai
    """

    data = execute_query(sql, fetch=True)

    if not data:
        print("Belum ada data.")
        return

    for row in data:
        print(f"ID Nilai    : {row[0]}")
        print(f"NIS         : {row[1]}")
        print(f"id Mapel    : {row[2]}")
        print(f"Tugas       : {row[3]}")
        print(f"UTS         : {row[4]}")
        print(f"UAS         : {row[5]}")
        print(f"Nilai Akhir : {row[6]}")
        print("--------------------------")

def update_nilai():
    print("\n=== Perbarui Data Nilai ===")

    nis = input("Masukkan NIS : ")
    id_mapel = input("Masukkan id Mapel : ")

    try:
        id_nilai = int(input("Masukkan id nilai baru : "))
        n_tugas = int(input("Nilai Tugas Baru : "))
        n_uts = int(input("Nilai UTS Baru : "))
        n_uas = int(input("Nilai UAS Baru : "))

        na = round((n_tugas + n_uts + n_uas) / 3, 2)

        sql = """UPDATE nilai 
                SET id_nilai=%s, n_tugas=%s, n_uts=%s, n_uas=%s, na=%s
                WHERE nis=%s AND id_mapel=%s"""

        affected = execute_query(
            sql,
            (id_nilai, n_tugas, n_uts, n_uas, na, nis, id_mapel)
        )

        if affected > 0:
            print("Data berhasil diperbarui!")
        else:
            print("Data tidak ditemukan!")

    except ValueError:
        print("Nilai harus angka!")

def delete_nilai():
    print("\n=== Hapus Data Nilai ===")

    show_nilai()
    id_nilai = input("Masukkan id Nilai : ")

    sql = "DELETE FROM nilai WHERE id_nilai=%s"
    affected = execute_query(sql, (id_nilai,))
    os.system("cls")

    if affected > 0:
        print("Data berhasil dihapus!")
    else:
        print("Data tidak ditemukan!")

def menu_nilai():
    while True:
        print("\n=== MENU DATA NILAI ===")
        print("1. Tambah Data Nilai")
        print("2. Tampilkan Data Nilai")
        print("3. Perbarui Data Nilai")
        print("4. Hapus Data Nilai")
        print("0. Keluar")

        pilih = input("Pilih : ")
        os.system("cls")

        if pilih == "1":
            insert_nilai()
        elif pilih == "2":
            show_nilai()
        elif pilih == "3":
            update_nilai()
        elif pilih == "4":
            delete_nilai()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid!")

##############################################

def menu_main():
    while True:
        print ("===== MENU UTAMA =====")
        print("1. Menu Siswa")
        print("2. Menu Mapel")
        print("3. Menu Nilai")
        print("0. Keluar")

        pilihan = input("Pilih Menu Untuk Melanjutkan : ")
        os.system("cls")

        if pilihan == "1":
            menu_siswa(db)
        elif pilihan == "2":
            menu_mapel(db)
        elif pilihan == "3":
            menu_nilai()
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")


if __name__=="__main__":
    print("")
    print("")
    print("PENCET ENTER DONG :v")
    input("")
    os.system("cls")
    menu_main()