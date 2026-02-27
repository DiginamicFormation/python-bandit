import subprocess
import hashlib
import yaml
import sqlite3

password = "admin123"

def hash_password(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()

def run_command(cmd):
    subprocess.run(cmd, shell=True)

def load_config(data):
    return yaml.load(data)

def get_user(conn, username):
    query = f"SELECT * FROM users WHERE username='{username}'"
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchall()
