import sqlite3

def init_db():
    conn = sqlite3.connect('hutang.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hutang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            nama_orang TEXT,
            jumlah INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def tambah_hutang(user_id, nama, jumlah):
    conn = sqlite3.connect('hutang.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO hutang (user_id, nama_orang, jumlah) VALUES (?, ?, ?)', 
                   (user_id, nama.lower(), jumlah))
    conn.commit()
    conn.close()

def bayar_hutang(user_id, nama, jumlah_bayar):
    conn = sqlite3.connect('hutang.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT SUM(jumlah) FROM hutang WHERE user_id = ? AND nama_orang = ?', (user_id, nama.lower()))
    total = cursor.fetchone()[0] or 0
    
    if str(jumlah_bayar).lower() == "total" or int(jumlah_bayar) >= total:
        cursor.execute('DELETE FROM hutang WHERE user_id = ? AND nama_orang = ?', (user_id, nama.lower()))
        status = "LUNAS total"
    else:
        cursor.execute('INSERT INTO hutang (user_id, nama_orang, jumlah) VALUES (?, ?, ?)', 
                       (user_id, nama.lower(), -int(jumlah_bayar)))
        status = f"berkurang, sisa: Rp{total - int(jumlah_bayar):,}"
        
    conn.commit()
    conn.close()
    return status

def get_hutang_user(user_id, nama):
    conn = sqlite3.connect('hutang.db')
    cursor = conn.cursor()
    cursor.execute('SELECT nama_orang, jumlah FROM hutang WHERE user_id = ? AND nama_orang = ?', (user_id, nama.lower()))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_hutang(user_id):
    conn = sqlite3.connect('hutang.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT nama_orang, SUM(jumlah) FROM hutang 
        WHERE user_id = ? GROUP BY nama_orang HAVING SUM(jumlah) > 0
    ''', (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return rows