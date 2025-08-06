from app import mysql
from passlib.hash import bcrypt

def create_user(username, password):
    hashed_pw = bcrypt.hash(password)
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_pw))
    mysql.connection.commit()
    cur.close()

def get_user_by_username(username):
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, username, password FROM users WHERE username=%s", (username,))
    user = cur.fetchone()
    cur.close()
    return user  # (id, username, password)

def verify_password(plain_pw, hashed_pw):
    return bcrypt.verify(plain_pw, hashed_pw)
