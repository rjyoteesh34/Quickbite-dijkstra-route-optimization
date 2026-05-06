from flask import Flask, render_template, request, jsonify, session, redirect
from graph import Graph, dijkstra, get_path
from data import CITIES
import hashlib
import hmac
import json
import os
import secrets
import time
from pathlib import Path
from datetime import timedelta

app = Flask(__name__)
app.secret_key = os.getenv("QUICKBITE_SECRET_KEY", secrets.token_hex(32))
app.config['SESSION_PERMANENT'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

USERS  = {}
ORDERS = {}
_order_num = [1]
BASE_DIR = Path(__file__).resolve().parent
STORE_DIR = BASE_DIR / "storage"
USERS_FILE = STORE_DIR / "users.json"
ORDERS_FILE = STORE_DIR / "orders.json"
COUNTER_FILE = STORE_DIR / "counter.json"

def _ensure_store():
    STORE_DIR.mkdir(parents=True, exist_ok=True)

def _read_json(path, default):
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def _write_json(path, data):
    _ensure_store()
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def _sync_order_counter():
    if not ORDERS:
        _order_num[0] = max(1, int(_read_json(COUNTER_FILE, {"next": 1}).get("next", 1)))
        return
    max_num = 0
    for oid in ORDERS.keys():
        if isinstance(oid, str) and oid.startswith("QB") and oid[2:].isdigit():
            max_num = max(max_num, int(oid[2:]))
    _order_num[0] = max(max_num + 1, _order_num[0])

def save_users():
    _write_json(USERS_FILE, USERS)

def save_orders():
    _write_json(ORDERS_FILE, ORDERS)
    _write_json(COUNTER_FILE, {"next": _order_num[0]})

def load_state():
    global USERS, ORDERS
    USERS = _read_json(USERS_FILE, {})
    ORDERS = _read_json(ORDERS_FILE, {})
    if not isinstance(USERS, dict):
        USERS = {}
    if not isinstance(ORDERS, dict):
        ORDERS = {}
    _sync_order_counter()

def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200000).hex()
    return {"salt": salt, "password_hash": hashed}

def verify_password(password, user_record):
    # Preferred format for new users
    if "salt" in user_record and "password_hash" in user_record:
        check = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            user_record["salt"].encode(),
            200000
        ).hex()
        return hmac.compare_digest(check, user_record["password_hash"])
    # Backward compatibility for old in-memory users
    if "password" in user_record:
        legacy = hashlib.sha256(password.encode()).hexdigest()
        return hmac.compare_digest(legacy, user_record["password"])
    return False

load_state()

def build_graph(city_name):
    g = Graph()
    cg = CITIES[city_name]["graph"]
    for nid, info in cg["nodes"].items(): g.add_location(nid, info["name"])
    for u, v, w in cg["edges"]: g.add_road(u, v, w)
    return g

def me(): return session.get("user")

def enrich_order(order):
    # Compute live ETA/progress from creation time for active deliveries.
    o = dict(order)
    status = o.get("status", "")
    if status.startswith("Cancelled") or status.startswith("Delivered"):
        o["current_stop_index"] = o.get("current_stop_index", 0)
        return o

    route = o.get("route_coords", [])
    initial_eta = int(o.get("eta_initial_mins", o.get("eta_mins", 0)))
    created_at = int(o.get("created_at_epoch", int(time.time())))
    elapsed = max(0, int((time.time() - created_at) // 60))
    remaining = max(0, initial_eta - elapsed)
    o["eta_mins"] = remaining

    if remaining == 0:
        o["status"] = "Delivered ✅"
        o["current_stop_index"] = len(route) - 1 if route else 0
    else:
        total_steps = max(1, len(route) - 1)
        travelled_steps = int(((initial_eta - remaining) / max(1, initial_eta)) * total_steps)
        o["current_stop_index"] = min(total_steps, travelled_steps)
        cur_name = route[o["current_stop_index"]]["name"] if route else "On route"
        o["status"] = f"Out for Delivery 🟢 · Near {cur_name}"

    # Persist dynamic status to keep server-side and UI consistent.
    ORDERS[o["order_id"]].update({
        "eta_mins": o["eta_mins"],
        "status": o["status"],
        "current_stop_index": o["current_stop_index"],
    })
    save_orders()
    return o

@app.route("/")
def root(): return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():
    load_state()
    if me(): return redirect("/home")
    if request.method == "GET": return render_template("auth.html", page="login")
    d = request.json or {}
    em = d.get("email","").strip().lower()
    pw = d.get("password","")
    u  = USERS.get(em)
    if not u or not verify_password(pw, u):
        return jsonify({"ok":False,"msg":"Invalid email or password"})
    session.permanent = True
    session["user"] = {"email":em,"name":u["name"],"phone":u["phone"]}
    return jsonify({"ok":True})

@app.route("/register", methods=["GET","POST"])
def register():
    load_state()
    if me(): return redirect("/home")
    if request.method == "GET": return render_template("auth.html", page="register")
    d     = request.json or {}
    email = d.get("email","").strip().lower()
    name  = d.get("name","").strip()
    phone = d.get("phone","").strip()
    pw    = d.get("password","")
    if not all([email,name,phone,pw]): return jsonify({"ok":False,"msg":"All fields are required"})
    if email in USERS: return jsonify({"ok":False,"msg":"Email already registered. Please login."})
    if len(pw) < 6: return jsonify({"ok":False,"msg":"Password must be at least 6 characters"})
    USERS[email] = {"name":name,"phone":phone,**hash_password(pw)}
    save_users()
    session.permanent = True
    session["user"] = {"email":email,"name":name,"phone":phone}
    return jsonify({"ok":True})

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/home")
def home():
    if not me(): return redirect("/login")
    return render_template("home.html", user=me(), cities=list(CITIES.keys()))

@app.route("/payment")
def payment():
    if not me(): return redirect("/login")
    return render_template("payment.html", user=me())

@app.route("/api/city/<city>")
def api_city(city):
    if not me(): return jsonify({"error":"Unauthorized"}),401
    c = CITIES.get(city)
    if not c: return jsonify({"error":"Not found"}),404
    rests = [{"id":r["id"],"name":r["name"],"area":r["area"],"cuisine":r["cuisine"],
              "rating":r["rating"],"delivery_time":r["delivery_time"],
              "min_order":r["min_order"],"emoji":r["emoji"],"node_id":r["node_id"],
              "has_biryani":any("biryani" in str(m.get("name","")).lower() for m in r.get("menu", []))}
             for r in c["restaurants"]]
    return jsonify({"center":c["center"],"zoom":c["zoom"],"banner":c["banner"],
                    "restaurants":rests,
                    "delivery_areas":{str(k):v for k,v in c["delivery_areas"].items()}})

@app.route("/api/menu/<city>/<rid>")
def api_menu(city, rid):
    if not me(): return jsonify({"error":"Unauthorized"}),401
    for r in CITIES.get(city,{}).get("restaurants",[]):
        if r["id"]==rid:
            return jsonify({"name":r["name"],"area":r["area"],"cuisine":r["cuisine"],"menu":r["menu"]})
    return jsonify({"error":"Not found"}),404

@app.route("/api/mapdata/<city>")
def api_mapdata(city):
    if not me(): return jsonify({"error":"Unauthorized"}),401
    c = CITIES.get(city)
    if not c: return jsonify({"error":"Not found"}),404
    nodes = [{"id":k,**v} for k,v in c["graph"]["nodes"].items()]
    seen,edges = set(),[]
    for u,v,w in c["graph"]["edges"]:
        key = tuple(sorted([u,v]))
        if key not in seen:
            edges.append({"from":u,"to":v,"weight":w}); seen.add(key)
    return jsonify({"nodes":nodes,"edges":edges})

@app.route("/api/initorder", methods=["POST"])
def api_initorder():
    if not me(): return jsonify({"ok":False,"msg":"Not logged in"}),401
    session["pending_order"] = request.json or {}
    return jsonify({"ok":True})

@app.route("/api/confirmpayment", methods=["POST"])
def api_confirmpayment():
    load_state()
    if not me(): return jsonify({"ok":False,"msg":"Not logged in"}),401
    d = request.json or {}
    pending = session.get("pending_order")
    if not pending: return jsonify({"ok":False,"msg":"No pending order"})
    city=pending.get("city"); rid=pending.get("restaurant_id")
    try:
        cust_node=int(pending.get("customer_node",0))
    except (TypeError, ValueError):
        return jsonify({"ok":False,"msg":"Invalid delivery area selected"})
    items=pending.get("items",[]); total=pending.get("total",0)
    c = CITIES.get(city)
    if not c: return jsonify({"ok":False,"msg":"City not found"})
    delivery_address = str(pending.get("delivery_address","") or "").strip()
    if not delivery_address:
        return jsonify({"ok":False,"msg":"Delivery address is required"})
    if cust_node not in c["delivery_areas"]:
        return jsonify({"ok":False,"msg":"Delivery area not serviceable"})
    rest = next((r for r in c["restaurants"] if r["id"]==rid),None)
    if not rest: return jsonify({"ok":False,"msg":"Restaurant not found"})
    g = build_graph(city)
    distances,previous = dijkstra(g, rest["node_id"])
    route = get_path(previous, rest["node_id"], cust_node)
    dist  = distances[cust_node]
    if dist==float('inf') or not route:
        return jsonify({"ok":False,"msg":"No delivery route found"})
    route_coords=[{"id":nid,"name":c["graph"]["nodes"][nid]["name"],
                   "lat":c["graph"]["nodes"][nid]["lat"],"lng":c["graph"]["nodes"][nid]["lng"],
                   "type":c["graph"]["nodes"][nid]["type"]} for nid in route]
    oid = f"QB{_order_num[0]:04d}"; _order_num[0]+=1
    agents=["Ravi Kumar 🛵","Priya Sharma 🛵","Arun Raj 🛵","Meena Devi 🛵"]
    order={"order_id":oid,"user_email":me()["email"],"city":city,
           "restaurant":rest["name"],"restaurant_area":rest["area"],
           "delivery_area":c["delivery_areas"][cust_node],"delivery_address":delivery_address,"items":items,"total":total,
           "distance_km":round(dist,1),"route":route,"route_coords":route_coords,
           "agent":agents[_order_num[0]%len(agents)],
           "eta_initial_mins":int(dist*4+10),"eta_mins":int(dist*4+10),
           "created_at_epoch":int(time.time()),
           "current_stop_index":0,
           "status":"Out for Delivery 🟢",
           "payment_method":d.get("payment_method","Card"),"payment_last4":d.get("last4","")}
    ORDERS[oid]=order
    save_orders()
    session.pop("pending_order",None)
    return jsonify({"ok":True,"order":enrich_order(order)})

@app.route("/api/myorders")
def api_myorders():
    load_state()
    if not me(): return jsonify([])
    mine = [o for o in reversed(list(ORDERS.values())) if o["user_email"]==me()["email"]]
    return jsonify([enrich_order(o) for o in mine])

@app.route("/api/cancelorder", methods=["POST"])
def api_cancelorder():
    load_state()
    if not me(): return jsonify({"ok":False,"msg":"Not logged in"}),401
    d = request.json or {}
    oid = (d.get("order_id") or "").strip()
    if not oid or oid not in ORDERS:
        return jsonify({"ok":False,"msg":"Order not found"}),404
    o = ORDERS[oid]
    if o["user_email"] != me()["email"]:
        return jsonify({"ok":False,"msg":"Unauthorized"}),403
    if str(o.get("status","")).startswith("Delivered"):
        return jsonify({"ok":False,"msg":"Delivered orders cannot be cancelled"})
    if str(o.get("status","")).startswith("Cancelled"):
        return jsonify({"ok":True,"order":o})

    o["status"] = "Cancelled ❌"
    o["eta_mins"] = 0
    o["current_stop_index"] = 0
    save_orders()
    return jsonify({"ok":True,"order":o})

@app.route("/api/cancelorderitem", methods=["POST"])
def api_cancelorderitem():
    load_state()
    if not me(): return jsonify({"ok":False,"msg":"Not logged in"}),401
    d = request.json or {}
    oid = (d.get("order_id") or "").strip()
    idx = d.get("item_index")
    if not oid or oid not in ORDERS:
        return jsonify({"ok":False,"msg":"Order not found"}),404
    o = ORDERS[oid]
    if o["user_email"] != me()["email"]:
        return jsonify({"ok":False,"msg":"Unauthorized"}),403
    if str(o.get("status","")).startswith("Delivered"):
        return jsonify({"ok":False,"msg":"Delivered orders cannot be modified"})
    if str(o.get("status","")).startswith("Cancelled"):
        return jsonify({"ok":False,"msg":"Cancelled orders cannot be modified"})
    try:
        idx = int(idx)
    except (TypeError, ValueError):
        return jsonify({"ok":False,"msg":"Invalid item index"})

    items = o.get("items", [])
    if idx < 0 or idx >= len(items):
        return jsonify({"ok":False,"msg":"Item not found in order"}),404

    # Remove exactly one line item from this order.
    items.pop(idx)
    if not items:
        o["items"] = []
        o["total"] = 0
        o["status"] = "Cancelled ❌ (All items removed)"
        o["eta_mins"] = 0
        o["current_stop_index"] = 0
        save_orders()
        return jsonify({"ok":True,"order":o})

    subtotal = sum(int(i.get("price",0)) * int(i.get("qty",1)) for i in items)
    o["items"] = items
    o["total"] = int(subtotal + 45)
    save_orders()
    return jsonify({"ok":True,"order":enrich_order(o)})

@app.route("/api/me")
def api_me(): return jsonify(me() or {})

if __name__=="__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1", port=5000)
