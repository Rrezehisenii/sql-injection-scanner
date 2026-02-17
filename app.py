from flask import Flask, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT)")
    c.execute("INSERT OR IGNORE INTO users (id, username) VALUES (1, 'admin')")
    conn.commit()
    conn.close()

@app.route("/user")
def get_user():
    user_id = request.args.get("id")
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    
    # intentionally vulnerable
    query = f"SELECT * FROM users WHERE id = {user_id}"
    try:
        result = c.execute(query).fetchall()
        return str(result)
    except Exception as e:
        return f"SQL Error: {e}", 500

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
