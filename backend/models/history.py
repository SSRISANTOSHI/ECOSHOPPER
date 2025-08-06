from app import mysql

def add_scan(user_id, barcode, product_name):
    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO history (user_id, barcode, product_name) VALUES (%s, %s, %s)",
        (user_id, barcode, product_name)
    )
    mysql.connection.commit()
    cur.close()

def update_eco_score(user_id, barcode, eco_score):
    cur = mysql.connection.cursor()
    cur.execute(
        "UPDATE history SET eco_score=%s WHERE user_id=%s AND barcode=%s",
        (eco_score, user_id, barcode)
    )
    mysql.connection.commit()
    cur.close()

def get_user_history(user_id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT barcode, product_name, eco_score, scanned_at FROM history WHERE user_id=%s", (user_id,))
    rows = cur.fetchall()
    cur.close()
    return rows
