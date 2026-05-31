import hashlib
import json
import os

DATABASE_FILE = "users_db.json"

def muat_data_user():
    """Memuat data user dari file JSON jika ada."""
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, 'r') as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}

def simpan_data_user(data):
    """Menyimpan data user ke file JSON."""
    with open(DATABASE_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def hitung_hash(password, algoritma):
    """Menghitung hash dari password menggunakan MD5 atau SHA-256."""
    password_bytes = password.encode('utf-8')
    if algoritma == 'md5':
        return hashlib.md5(password_bytes).hexdigest()
    elif algoritma == 'sha256':
        return hashlib.sha256(password_bytes).hexdigest()
    return None

def registrasi_akun():
    print("\n=== MENU REGISTRASI ===")
    username = input("Masukkan Username baru: ").strip()
    
    db = muat_data_user()
    if username in db:
        print("[-] Username sudah terdaftar! Silakan gunakan username lain.")
        return

    password_asli = input("Masukkan Password baru: ")
    
    # Proses Hashing sesuai ketentuan soal
    hash_md5 = hitung_hash(password_asli, 'md5')
    hash_sha256 = hitung_hash(password_asli, 'sha256')
    
    # Menampilkan password asli dan hasil hash ke layar
    print("\n[PROSES HASHING REGISTRASI]")
    print(f"-> Password Asli      : {password_asli}")
    print(f"-> Hasil Hash MD5     : {hash_md5}")
    print(f"-> Hasil Hash SHA-256 : {hash_sha256}")
    
    # Menyimpan data (menggunakan SHA-256 untuk keamanan basis data)
    db[username] = {
        "md5_hash": hash_md5,
        "sha256_hash": hash_sha256
    }
    simpan_data_user(db)
    print("\n[+] Registrasi Berhasil! Data telah disimpan ke JSON.")

def login_pengguna():
    print("\n=== MENU LOGIN ===")
    username = input("Username: ").strip()
    password_input = input("Password: ")
    
    db = muat_data_user()
    if username not in db:
        print("[-] Username tidak ditemukan!")
        return
    
    print("\n[PROSES VERIFIKASI LOGIN]")
    # Menghitung hash dari password yang diinput saat login
    hash_input_md5 = hitung_hash(password_input, 'md5')
    hash_input_sha256 = hitung_hash(password_input, 'sha256')
    
    hash_saved_md5 = db[username]["md5_hash"]
    hash_saved_sha256 = db[username]["sha256_hash"]
    
    print(f"-> Hash MD5 Input  : {hash_input_md5}")
    print(f"-> Hash MD5 Target : {hash_saved_md5}")
    print(f"-> Hash SHA-256 Input  : {hash_input_sha256}")
    print(f"-> Hash SHA-256 Target : {hash_saved_sha256}")
    
    # Melakukan verifikasi kecocokan hash
    if hash_input_sha256 == hash_saved_sha256:
        print("\n[+] LOGIN BERHASIL! Selamat datang, " + username)
    else:
        print("\n[-] LOGIN GAGAL! Password yang Anda masukkan salah.")

def main():
    while True:
        print("\n======================================")
        print("SISTEM LOGIN SEDERHANA1" \
        "")
        print("======================================")
        print("1. Registrasi Akun")
        print("2. Login Pengguna")
        print("3. Keluar")
        pilihan = input("Pilih menu (1/2/3): ").strip()
        
        if pilihan == '1':
            registrasi_akun()
        elif pilihan == '2':
            login_pengguna()
        elif pilihan == '3':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("[-] Pilihan tidak valid.")

if __name__ == "__main__":
    main()
