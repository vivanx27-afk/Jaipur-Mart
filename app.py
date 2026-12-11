"""Jaipur Mart API (Python / Flask + SQLite). Calls the Java service to build GST invoices.
Run:  pip install -r requirements.txt && python app.py   ->  http://localhost:5000
"""
import os, sqlite3, subprocess, time, json
from flask import Flask, jsonify, request, send_from_directory

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB = os.path.join(os.path.dirname(__file__), "orders.db")
app = Flask(__name__, static_folder=ROOT, static_url_path="")

def db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS orders(id TEXT PRIMARY KEY, customer TEXT, items TEXT, invoice TEXT, created REAL)")
    return con

@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")

@app.get("/api/health")
def health():
    return jsonify(ok=True)

@app.get("/api/delivery/<pin>")
def delivery(pin):
    if not (pin.isdigit() and len(pin) == 6):
        return jsonify(error="Enter a 6-digit pincode"), 400
    local = pin.startswith("302")
    return jsonify(days="1-2" if local else "4-6", fragile_note="Double-boxed with foam padding")

def make_invoice(order_id, customer, items):
    lines = "\n".join(f'{i["name"].replace(",", " ")},{int(i["qty"])},{int(i["price"])}' for i in items)
    java_dir = os.path.join(ROOT, "java")
    try:
        r = subprocess.run(["java", "-cp", java_dir, "InvoiceService", order_id, customer],
                           input=lines, capture_output=True, text=True, timeout=10)
        return r.stdout or r.stderr
    except FileNotFoundError:
        return "Java runtime not found. Install a JDK and run: javac java/InvoiceService.java"

@app.post("/api/orders")
def create_order():
    data = request.get_json(force=True)
    customer = str(data.get("customer", "Guest"))[:60]
    items = data.get("items", [])
    order_id = "JM" + str(int(time.time() * 1000))[-8:]
    invoice = make_invoice(order_id, customer, items)
    with db() as con:
        con.execute("INSERT INTO orders VALUES(?,?,?,?,?)", (order_id, customer, json.dumps(items), invoice, time.time()))
    return jsonify(order_id=order_id, status="Placed", invoice=invoice)

@app.get("/api/orders")
def list_orders():
    with db() as con:
        rows = con.execute("SELECT id, customer, created FROM orders ORDER BY created DESC LIMIT 50").fetchall()
    return jsonify([{"id": r[0], "customer": r[1], "created": r[2]} for r in rows])

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
