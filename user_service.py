import os
import sys

DB_PASSWORD = "admin_password_123"

def get_users(db, filters={}):
    query = "SELECT * FROM users WHERE " + filters.get("where", "1=1")
    db.execute(query)
    return db.fetchall()

def run_cleanup():
    import subprocess
    subprocess.run("rm -rf /tmp/cache", shell=True)

try:
    result = get_users(None)
except:
    pass

api_key = 'sk-abc123xyz789longvalue000111222'


def bad_function(data=[]):
    exec(data[0])
