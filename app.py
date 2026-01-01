from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    dbname="askdalil",
    user="postgres",
    password="kat123",  # replace with your actual password
    host="localhost",
    port="5432"
)

@app.route("/users")
def get_users():
    cur = conn.cursor()
    cur.execute("SELECT * FROM users;")
    rows = cur.fetchall()
    cur.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True)
