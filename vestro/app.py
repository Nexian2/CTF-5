import os
import sqlite3
from flask import Flask, request, session, redirect, url_for, make_response
from markupsafe import Markup

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "vestro_dev_key_2025")
FLAG = os.environ.get("FLAG", "BakaCTF{A1d3nP1erc3?}")
DB = "/tmp/vestro.db"

def db():
    return sqlite3.connect(DB)

def init():
    c = db()
    c.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT,
        actor TEXT,
        level TEXT,
        action TEXT,
        detail TEXT
    )""")
    c.executemany("INSERT OR IGNORE INTO users VALUES(NULL,?,?,?)", [
        ("staff",  "V3str0St4ff#",   "staff"),
        ("admin",  "Adm!nV3str0_99", "admin"),
    ])
    c.executemany("INSERT OR IGNORE INTO logs VALUES(NULL,?,?,?,?,?)", [
        ("2025-04-10 07:58:01", "system", "INFO",  "startup",       "Application initialized"),
        ("2025-04-10 08:02:14", "staff",  "INFO",  "auth.login",    "Staff session started"),
        ("2025-04-10 08:15:30", "staff",  "INFO",  "orders.view",   "Viewed order list"),
        ("2025-04-10 09:03:44", "system", "INFO",  "sync.inventory","Inventory sync completed"),
        ("2025-04-10 09:31:17", "staff",  "INFO",  "orders.update", "Order #5521 marked as shipped"),
        ("2025-04-10 10:02:55", "system", "WARN",  "payment.gw",   "Payment gateway timeout — retrying"),
        ("2025-04-10 10:15:00", "admin",  "INFO",  "auth.login",    "Admin session started"),
        ("2025-04-10 10:17:22", "admin",  "INFO",  "logs.view",     "Reviewed staff activity"),
        ("2025-04-10 10:19:04", "admin",  "DEBUG", "flag.submit",   f"CTF validation token submitted — {FLAG}"),
        ("2025-04-10 11:00:01", "system", "INFO",  "report.daily",  "Daily report generated"),
        ("2025-04-10 11:45:30", "staff",  "INFO",  "orders.update", "Order #5498 status updated"),
        ("2025-04-10 12:00:00", "system", "INFO",  "health.check",  "All systems operational"),
    ])
    c.commit()
    c.close()

def auth():
    return session.get("user"), session.get("role")

def G(s):
    return Markup(s)

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=DM+Serif+Display&display=swap" rel="stylesheet">'

CSS = """<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --ink:#0f0f0f;
  --white:#ffffff;
  --s50:#f9f9f9;
  --s100:#f2f2f2;
  --s200:#e5e5e5;
  --s400:#aaaaaa;
  --s600:#666666;
  --s800:#333333;
  --r:4px;
  --sans:'Inter',sans-serif;
  --serif:'DM Serif Display',serif;
}
body{font-family:var(--sans);background:var(--white);color:var(--ink);font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
a:hover{color:var(--s600)}
input,button,select,textarea{font-family:inherit;font-size:inherit}
</style>"""

NAV_CSS = """<style>
nav{height:58px;border-bottom:1px solid var(--s200);display:flex;align-items:center;justify-content:space-between;padding:0 3rem;background:var(--white);position:sticky;top:0;z-index:50}
.nav-brand{font-family:var(--serif);font-size:20px;letter-spacing:0.02em;color:var(--ink)}
.nav-links{display:flex;gap:2.5rem;font-size:13px;color:var(--s600);font-weight:500;letter-spacing:0.03em}
.nav-links a:hover{color:var(--ink)}
.nav-right{display:flex;gap:1.5rem;font-size:13px;color:var(--s600);font-weight:500}
</style>"""

def nav(extra=""):
    return f"""<nav>
  <a class="nav-brand" href="/">VESTRO</a>
  <div class="nav-links">
    <a href="/shop">Shop</a>
    <a href="/collections">Collections</a>
    <a href="/about">About</a>
    <a href="/contact">Contact</a>
  </div>
  <div class="nav-right">{extra}</div>
</nav>"""

def page(title, body, extra_css="", extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Vestro</title>
{FONTS}
{CSS}
{NAV_CSS}
{extra_css}
{extra_head}
</head>
<body>
{body}
</body>
</html>"""

@app.route("/")
def index():
    body = nav() + """
<div style="padding:7rem 3rem 5rem;max-width:720px">
  <p style="font-size:12px;letter-spacing:0.18em;text-transform:uppercase;color:var(--s400);font-weight:500;margin-bottom:1.25rem">New Season 2025</p>
  <h1 style="font-family:var(--serif);font-size:clamp(48px,6vw,80px);line-height:1.05;letter-spacing:-0.01em;margin-bottom:1.5rem;color:var(--ink)">Objects made<br>to outlast trends.</h1>
  <p style="font-size:17px;color:var(--s600);max-width:460px;line-height:1.75;margin-bottom:2.5rem">Vestro produces precision-built goods for the considered consumer. No excess. No compromise.</p>
  <div style="display:flex;gap:12px">
    <a href="/shop" style="display:inline-block;padding:13px 32px;background:var(--ink);color:var(--white);font-size:13px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;border-radius:var(--r)">Shop Now</a>
    <a href="/collections" style="display:inline-block;padding:13px 32px;border:1px solid var(--s200);color:var(--s800);font-size:13px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;border-radius:var(--r)">Collections</a>
  </div>
</div>
<div style="border-top:1px solid var(--s200);border-bottom:1px solid var(--s200);padding:16px 3rem;display:flex;gap:3rem;overflow-x:auto;white-space:nowrap">
  <span style="font-size:12px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);font-weight:500">Free shipping above Rp 500.000</span>
  <span style="font-size:12px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);font-weight:500">30-day returns</span>
  <span style="font-size:12px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);font-weight:500">2-year warranty</span>
  <span style="font-size:12px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);font-weight:500">Secure checkout</span>
</div>
<section style="padding:5rem 3rem">
  <p style="font-size:12px;letter-spacing:0.18em;text-transform:uppercase;color:var(--s400);font-weight:500;margin-bottom:2rem">Featured</p>
  <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1.5rem">
    <div style="border:1px solid var(--s200);border-radius:var(--r)">
      <div style="height:240px;background:var(--s50);display:flex;align-items:center;justify-content:center">
        <span style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:var(--s400);font-family:var(--sans)">WORKSPACE</span>
      </div>
      <div style="padding:1.1rem 1.25rem">
        <p style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);margin-bottom:6px">Workspace</p>
        <p style="font-size:15px;font-weight:500;margin-bottom:4px">Leather Desk Pad XL</p>
        <p style="font-size:14px;color:var(--s600)">Rp 489.000</p>
      </div>
    </div>
    <div style="border:1px solid var(--s200);border-radius:var(--r)">
      <div style="height:240px;background:var(--s50);display:flex;align-items:center;justify-content:center">
        <span style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:var(--s400);font-family:var(--sans)">CARRY</span>
      </div>
      <div style="padding:1.1rem 1.25rem">
        <p style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);margin-bottom:6px">Carry</p>
        <p style="font-size:15px;font-weight:500;margin-bottom:4px">Canvas Tote No.3</p>
        <p style="font-size:14px;color:var(--s600)">Rp 329.000</p>
      </div>
    </div>
    <div style="border:1px solid var(--s200);border-radius:var(--r)">
      <div style="height:240px;background:var(--s50);display:flex;align-items:center;justify-content:center">
        <span style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:var(--s400);font-family:var(--sans)">OBJECTS</span>
      </div>
      <div style="padding:1.1rem 1.25rem">
        <p style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);margin-bottom:6px">Objects</p>
        <p style="font-size:15px;font-weight:500;margin-bottom:4px">Matte Steel Pen</p>
        <p style="font-size:14px;color:var(--s600)">Rp 189.000</p>
      </div>
    </div>
    <div style="border:1px solid var(--s200);border-radius:var(--r)">
      <div style="height:240px;background:var(--s50);display:flex;align-items:center;justify-content:center">
        <span style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:var(--s400);font-family:var(--sans)">TECH</span>
      </div>
      <div style="padding:1.1rem 1.25rem">
        <p style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);margin-bottom:6px">Tech</p>
        <p style="font-size:15px;font-weight:500;margin-bottom:4px">65W Braided Charger</p>
        <p style="font-size:14px;color:var(--s600)">Rp 419.000</p>
      </div>
    </div>
  </div>
</section>
<footer style="border-top:1px solid var(--s200);padding:2rem 3rem;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--s400)">
  <span>2025 Vestro. All rights reserved.</span>
  <span>Jakarta, Indonesia</span>
</footer>"""
    return page("Home", body)


@app.route("/shop")
def shop():
    products = [
        ("Leather Desk Pad XL","Workspace","489.000"),
        ("Oak Monitor Riser","Workspace","549.000"),
        ("Cable Organiser Set","Workspace","179.000"),
        ("Canvas Tote No.3","Carry","329.000"),
        ("Sling Pack 8L","Carry","459.000"),
        ("Waxed Roll-Top Bag","Carry","699.000"),
        ("Hardcover Journal A5","Objects","149.000"),
        ("Matte Steel Pen","Objects","189.000"),
        ("Ceramic Mug 350ml","Objects","229.000"),
        ("65W Braided Charger","Tech","419.000"),
        ("USB-C Hub 7-in-1","Tech","589.000"),
        ("Aluminium Phone Stand","Tech","219.000"),
    ]
    cards = ""
    for name, cat, price in products:
        cards += f"""<div style="border:1px solid var(--s200);border-radius:var(--r)">
      <div style="height:200px;background:var(--s50);display:flex;align-items:center;justify-content:center">
        <span style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:var(--s400)">{cat.upper()}</span>
      </div>
      <div style="padding:1rem 1.25rem">
        <p style="font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);margin-bottom:6px">{cat}</p>
        <p style="font-size:14px;font-weight:500;margin-bottom:4px">{name}</p>
        <p style="font-size:14px;color:var(--s600)">Rp {price}</p>
      </div>
    </div>"""

    body = nav() + f"""
<div style="padding:3rem 3rem 2rem;border-bottom:1px solid var(--s200)">
  <h1 style="font-family:var(--serif);font-size:32px;margin-bottom:6px">All Products</h1>
  <p style="font-size:14px;color:var(--s400)">{len(products)} items</p>
</div>
<div style="padding:2.5rem 3rem">
  <div style="display:flex;gap:10px;margin-bottom:2rem;flex-wrap:wrap">
    {''.join(f'<button style="padding:7px 18px;border:1px solid var(--s200);background:none;cursor:pointer;border-radius:var(--r);font-size:13px;color:var(--s600)">{c}</button>' for c in ["All","Workspace","Carry","Objects","Tech"])}
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1.5rem">{cards}</div>
</div>"""
    return page("Shop", body)


@app.route("/collections")
def collections():
    body = nav() + """
<div style="padding:5rem 3rem;max-width:800px">
  <h1 style="font-family:var(--serif);font-size:40px;margin-bottom:2rem">Collections</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5rem">
    <div style="border:1px solid var(--s200);border-radius:var(--r);padding:2.5rem">
      <p style="font-size:11px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);margin-bottom:1rem">Volume I</p>
      <p style="font-family:var(--serif);font-size:24px;margin-bottom:1rem">The Workspace Edit</p>
      <p style="font-size:14px;color:var(--s600);line-height:1.7">Curated tools for the intentional workspace. Less clutter, more clarity.</p>
    </div>
    <div style="border:1px solid var(--s200);border-radius:var(--r);padding:2.5rem">
      <p style="font-size:11px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);margin-bottom:1rem">Volume II</p>
      <p style="font-family:var(--serif);font-size:24px;margin-bottom:1rem">Carry Forward</p>
      <p style="font-size:14px;color:var(--s600);line-height:1.7">Bags and pouches built for daily use without daily replacement.</p>
    </div>
  </div>
</div>"""
    return page("Collections", body)


@app.route("/about")
def about():
    body = nav() + """
<div style="max-width:660px;margin:0 auto;padding:5rem 2rem">
  <p style="font-size:12px;letter-spacing:0.16em;text-transform:uppercase;color:var(--s400);font-weight:500;margin-bottom:1.5rem">Studio</p>
  <h1 style="font-family:var(--serif);font-size:42px;line-height:1.15;margin-bottom:2rem">We build for the long run.</h1>
  <p style="font-size:16px;line-height:1.8;color:var(--s600);margin-bottom:1.25rem">Vestro was started in 2020 with the belief that most consumer goods are designed to fail. We set out to prove otherwise.</p>
  <p style="font-size:16px;line-height:1.8;color:var(--s600);margin-bottom:1.25rem">Every item we make is stress-tested, thoughtfully proportioned, and built from materials that earn their cost. We reject the disposable.</p>
  <p style="font-size:16px;line-height:1.8;color:var(--s600);margin-bottom:3rem">Headquartered in Jakarta. Shipping across Southeast Asia.</p>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;border-top:1px solid var(--s200);padding-top:2.5rem">
    <div><p style="font-family:var(--serif);font-size:36px;margin-bottom:6px">58</p><p style="font-size:13px;color:var(--s400)">Products</p></div>
    <div><p style="font-family:var(--serif);font-size:36px;margin-bottom:6px">18k</p><p style="font-size:13px;color:var(--s400)">Orders shipped</p></div>
    <div><p style="font-family:var(--serif);font-size:36px;margin-bottom:6px">5yr</p><p style="font-size:13px;color:var(--s400)">In operation</p></div>
  </div>
</div>"""
    return page("About", body)


@app.route("/contact")
def contact():
    body = nav() + """
<div style="max-width:520px;margin:0 auto;padding:5rem 2rem">
  <h1 style="font-family:var(--serif);font-size:32px;margin-bottom:2rem">Get in touch</h1>
  <div style="margin-bottom:1.1rem"><label style="display:block;font-size:12px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;color:var(--s600);margin-bottom:6px">Name</label>
  <input type="text" style="width:100%;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;color:var(--ink)" placeholder="Your name"></div>
  <div style="margin-bottom:1.1rem"><label style="display:block;font-size:12px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;color:var(--s600);margin-bottom:6px">Email</label>
  <input type="email" style="width:100%;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;color:var(--ink)" placeholder="you@email.com"></div>
  <div style="margin-bottom:1.5rem"><label style="display:block;font-size:12px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;color:var(--s600);margin-bottom:6px">Message</label>
  <textarea style="width:100%;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;resize:vertical;min-height:120px;color:var(--ink)" placeholder="How can we help?"></textarea></div>
  <button style="padding:12px 32px;background:var(--ink);color:var(--white);border:none;border-radius:var(--r);cursor:pointer;font-size:13px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase">Send Message</button>
  <div style="margin-top:3rem;border-top:1px solid var(--s200);padding-top:2rem;font-size:14px;color:var(--s600);line-height:2.2">
    <p>hello@vestro.id</p><p>+62 21 5060 7890</p><p>Jl. Gatot Subroto Kav. 27, Jakarta Selatan</p>
  </div>
</div>"""
    return page("Contact", body)


@app.route("/robots.txt")
def robots():
    r = make_response(
        "User-agent: *\n"
        "Disallow: /staff-login\n"
        "Disallow: /dashboard\n"
        "Disallow: /admin\n"
        "\n"
        "# TODO: rotate staging credentials before production push\n"
        "# staff login — staff:V3str0St4ff#\n"
    )
    r.headers["Content-Type"] = "text/plain"
    return r


PORTAL_CSS = """<style>
body{display:flex;align-items:center;justify-content:center;min-height:100vh;background:var(--s50)}
.card{background:var(--white);border:1px solid var(--s200);border-radius:8px;padding:2.75rem;width:100%;max-width:380px}
.card-brand{font-family:var(--serif);font-size:18px;color:var(--ink);margin-bottom:2rem}
.card-title{font-size:22px;font-weight:600;margin-bottom:6px}
.card-sub{font-size:13px;color:var(--s400);margin-bottom:2rem}
.form-label{display:block;font-size:11px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:var(--s600);margin-bottom:6px}
.form-input{width:100%;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;font-size:14px;color:var(--ink);transition:border-color .15s}
.form-input:focus{border-color:var(--s600)}
.form-group{margin-bottom:1.1rem}
.btn-submit{width:100%;padding:12px;background:var(--ink);color:var(--white);border:none;border-radius:var(--r);cursor:pointer;font-size:13px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;margin-top:6px}
.error{font-size:13px;color:#b91c1c;background:#fef2f2;border:1px solid #fecaca;padding:10px 14px;border-radius:var(--r);margin-bottom:1.25rem}
</style>"""


@app.route("/staff-login", methods=["GET","POST"])
def staff_login():
    error = ""
    if request.method == "POST":
        u = request.form.get("username","").strip()
        p = request.form.get("password","").strip()
        c = db()
        row = c.execute(
            "SELECT username,role FROM users WHERE username=? AND password=?", (u,p)
        ).fetchone()
        c.close()
        if row:
            session["user"] = row[0]
            session["role"] = row[1]
            return redirect("/admin" if row[1] == "admin" else "/dashboard")
        error = "Invalid username or password."

    err_html = f'<div class="error">{error}</div>' if error else ""
    body = f"""
<div class="card">
  <p class="card-brand">VESTRO</p>
  <h1 class="card-title">Staff Portal</h1>
  <p class="card-sub">Sign in to access the management console.</p>
  {err_html}
  <form method="POST" autocomplete="off">
    <div class="form-group"><label class="form-label">Username</label><input class="form-input" name="username" type="text"></div>
    <div class="form-group"><label class="form-label">Password</label><input class="form-input" name="password" type="password"></div>
    <button class="btn-submit" type="submit">Sign In</button>
  </form>
</div>"""
    return page("Staff Login", body, PORTAL_CSS)


SIDEBAR_CSS = """<style>
body{display:flex;min-height:100vh;background:var(--s50)}
.sidebar{width:230px;background:var(--white);border-right:1px solid var(--s200);display:flex;flex-direction:column;padding:1.75rem 0;position:fixed;top:0;bottom:0;flex-shrink:0}
.sb-brand{font-family:var(--serif);font-size:18px;padding:0 1.5rem;margin-bottom:2rem}
.sb-section{font-size:10px;letter-spacing:0.14em;text-transform:uppercase;color:var(--s400);font-weight:600;padding:0 1.5rem;margin:1rem 0 6px}
.sb-link{display:block;font-size:14px;padding:9px 1.5rem;color:var(--s600);border-left:2px solid transparent;transition:all .12s}
.sb-link:hover{color:var(--ink);background:var(--s50)}
.sb-link.active{color:var(--ink);border-left-color:var(--ink);background:var(--s50);font-weight:500}
.sb-foot{margin-top:auto;padding:1.25rem 1.5rem;border-top:1px solid var(--s100);font-size:12px;color:var(--s400)}
.main{margin-left:230px;flex:1;padding:2.5rem;max-width:1080px}
.pg-title{font-size:22px;font-weight:600;letter-spacing:-0.01em;margin-bottom:4px}
.pg-sub{font-size:13px;color:var(--s400);margin-bottom:2rem}
.card-box{background:var(--white);border:1px solid var(--s200);border-radius:6px;padding:1.5rem;margin-bottom:1.5rem}
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-bottom:1.5rem}
.stat{background:var(--white);border:1px solid var(--s200);border-radius:6px;padding:1.25rem}
.stat-lbl{font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);font-weight:600;margin-bottom:8px}
.stat-val{font-size:28px;font-weight:600;letter-spacing:-0.02em}
.stat-note{font-size:12px;color:var(--s400);margin-top:4px}
table{width:100%;border-collapse:collapse;font-size:14px}
th{text-align:left;padding:10px 14px;font-size:10px;letter-spacing:0.1em;text-transform:uppercase;color:var(--s400);font-weight:600;border-bottom:1px solid var(--s200)}
td{padding:11px 14px;border-bottom:1px solid var(--s100);color:var(--s800)}
tr:last-child td{border-bottom:none}
tr:hover td{background:var(--s50)}
.pill{display:inline-block;font-size:11px;font-weight:600;padding:2px 9px;border-radius:3px}
.pill-blue{background:#eff6ff;color:#1d4ed8}
.pill-green{background:#f0fdf4;color:#15803d}
.pill-amber{background:#fffbeb;color:#b45309}
.pill-red{background:#fef2f2;color:#b91c1c}
.pill-gray{background:var(--s100);color:var(--s600)}
</style>"""


def sidebar(active, role, user):
    admin_links = ""
    if role == "admin":
        admin_links = """<p class="sb-section">Admin</p>
    <a href="/admin" class="sb-link {}">Admin Panel</a>
    <a href="/admin/logs" class="sb-link {}">Log Analysis</a>""".format(
            "active" if active == "admin-home" else "",
            "active" if active == "admin-logs" else "",
        )

    return f"""<aside class="sidebar">
  <p class="sb-brand">VESTRO</p>
  <p class="sb-section">Overview</p>
  <a href="/dashboard" class="sb-link {'active' if active=='home' else ''}">Dashboard</a>
  <a href="/dashboard/orders" class="sb-link {'active' if active=='orders' else ''}">Orders</a>
  <a href="/dashboard/inventory" class="sb-link {'active' if active=='inventory' else ''}">Inventory</a>
  <a href="/dashboard/customers" class="sb-link {'active' if active=='customers' else ''}">Customers</a>
  <p class="sb-section">System</p>
  <a href="/dashboard/logs" class="sb-link {'active' if active=='logs' else ''}">Activity Logs</a>
  {admin_links}
  <a href="/logout" class="sb-link">Sign Out</a>
  <div class="sb-foot">Logged in as {user}</div>
</aside>"""


@app.route("/dashboard")
def dashboard():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    body = sidebar("home", role, user) + """
<main class="main">
  <p class="pg-title">Dashboard</p>
  <p class="pg-sub">Overview for today.</p>
  <div class="stat-grid">
    <div class="stat"><p class="stat-lbl">Total Orders</p><p class="stat-val">3,241</p><p class="stat-note">+9% this month</p></div>
    <div class="stat"><p class="stat-lbl">Revenue</p><p class="stat-val">97.4M</p><p class="stat-note">+6% this month</p></div>
    <div class="stat"><p class="stat-lbl">Customers</p><p class="stat-val">1,488</p><p class="stat-note">Stable</p></div>
    <div class="stat"><p class="stat-lbl">Pending</p><p class="stat-val">42</p><p class="stat-note">Needs review</p></div>
  </div>
  <div class="card-box">
    <p style="font-size:15px;font-weight:600;margin-bottom:1rem">Recent Orders</p>
    <table>
      <thead><tr><th>Order</th><th>Customer</th><th>Product</th><th>Amount</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td>#9201</td><td>Budi Santoso</td><td>Leather Desk Pad XL</td><td>Rp 489.000</td><td><span class="pill pill-blue">Processing</span></td></tr>
        <tr><td>#9200</td><td>Anisa Rahma</td><td>Sling Pack 8L</td><td>Rp 459.000</td><td><span class="pill pill-green">Shipped</span></td></tr>
        <tr><td>#9199</td><td>Dimas Prayoga</td><td>65W Braided Charger</td><td>Rp 419.000</td><td><span class="pill pill-green">Shipped</span></td></tr>
        <tr><td>#9198</td><td>Siti Nuraini</td><td>Hardcover Journal A5</td><td>Rp 149.000</td><td><span class="pill pill-amber">Pending</span></td></tr>
        <tr><td>#9197</td><td>Rizky Fajar</td><td>Oak Monitor Riser</td><td>Rp 549.000</td><td><span class="pill pill-green">Delivered</span></td></tr>
        <tr><td>#9196</td><td>Maya Dewi</td><td>Canvas Tote No.3</td><td>Rp 329.000</td><td><span class="pill pill-green">Delivered</span></td></tr>
      </tbody>
    </table>
  </div>
</main>"""
    return page("Dashboard", body, SIDEBAR_CSS)


@app.route("/dashboard/orders")
def dash_orders():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    body = sidebar("orders", role, user) + """
<main class="main">
  <p class="pg-title">Orders</p>
  <p class="pg-sub">3,241 total orders to date.</p>
  <div class="card-box">
    <table>
      <thead><tr><th>Order</th><th>Date</th><th>Customer</th><th>Items</th><th>Total</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td>#9201</td><td>2025-04-14</td><td>Budi Santoso</td><td>1</td><td>Rp 489.000</td><td><span class="pill pill-blue">Processing</span></td></tr>
        <tr><td>#9200</td><td>2025-04-14</td><td>Anisa Rahma</td><td>2</td><td>Rp 788.000</td><td><span class="pill pill-green">Shipped</span></td></tr>
        <tr><td>#9199</td><td>2025-04-13</td><td>Dimas Prayoga</td><td>1</td><td>Rp 419.000</td><td><span class="pill pill-green">Shipped</span></td></tr>
        <tr><td>#9198</td><td>2025-04-13</td><td>Siti Nuraini</td><td>3</td><td>Rp 557.000</td><td><span class="pill pill-amber">Pending</span></td></tr>
        <tr><td>#9197</td><td>2025-04-12</td><td>Rizky Fajar</td><td>1</td><td>Rp 549.000</td><td><span class="pill pill-green">Delivered</span></td></tr>
        <tr><td>#9196</td><td>2025-04-12</td><td>Maya Dewi</td><td>1</td><td>Rp 329.000</td><td><span class="pill pill-green">Delivered</span></td></tr>
        <tr><td>#9195</td><td>2025-04-11</td><td>Hendra Wibowo</td><td>2</td><td>Rp 608.000</td><td><span class="pill pill-green">Delivered</span></td></tr>
      </tbody>
    </table>
  </div>
</main>"""
    return page("Orders", body, SIDEBAR_CSS)


@app.route("/dashboard/inventory")
def dash_inventory():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    body = sidebar("inventory", role, user) + """
<main class="main">
  <p class="pg-title">Inventory</p>
  <p class="pg-sub">Current stock levels across all SKUs.</p>
  <div class="card-box">
    <table>
      <thead><tr><th>SKU</th><th>Product</th><th>Category</th><th>Stock</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td>VST-001</td><td>Leather Desk Pad XL</td><td>Workspace</td><td>84</td><td><span class="pill pill-green">In Stock</span></td></tr>
        <tr><td>VST-002</td><td>Oak Monitor Riser</td><td>Workspace</td><td>12</td><td><span class="pill pill-amber">Low Stock</span></td></tr>
        <tr><td>VST-003</td><td>Canvas Tote No.3</td><td>Carry</td><td>0</td><td><span class="pill pill-red">Out of Stock</span></td></tr>
        <tr><td>VST-004</td><td>Sling Pack 8L</td><td>Carry</td><td>56</td><td><span class="pill pill-green">In Stock</span></td></tr>
        <tr><td>VST-005</td><td>Matte Steel Pen</td><td>Objects</td><td>210</td><td><span class="pill pill-green">In Stock</span></td></tr>
        <tr><td>VST-006</td><td>65W Braided Charger</td><td>Tech</td><td>9</td><td><span class="pill pill-amber">Low Stock</span></td></tr>
      </tbody>
    </table>
  </div>
</main>"""
    return page("Inventory", body, SIDEBAR_CSS)


@app.route("/dashboard/customers")
def dash_customers():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    body = sidebar("customers", role, user) + """
<main class="main">
  <p class="pg-title">Customers</p>
  <p class="pg-sub">Registered customer accounts.</p>
  <div class="card-box">
    <table>
      <thead><tr><th>ID</th><th>Name</th><th>Email</th><th>Orders</th><th>Total Spend</th></tr></thead>
      <tbody>
        <tr><td>#1001</td><td>Budi Santoso</td><td>budi@email.com</td><td>14</td><td>Rp 4.820.000</td></tr>
        <tr><td>#1002</td><td>Anisa Rahma</td><td>anisa@email.com</td><td>8</td><td>Rp 2.940.000</td></tr>
        <tr><td>#1003</td><td>Dimas Prayoga</td><td>dimas@email.com</td><td>5</td><td>Rp 1.680.000</td></tr>
        <tr><td>#1004</td><td>Siti Nuraini</td><td>siti@email.com</td><td>22</td><td>Rp 7.310.000</td></tr>
        <tr><td>#1005</td><td>Rizky Fajar</td><td>rizky@email.com</td><td>3</td><td>Rp 1.200.000</td></tr>
      </tbody>
    </table>
  </div>
</main>"""
    return page("Customers", body, SIDEBAR_CSS)


@app.route("/dashboard/logs")
def dash_logs():
    user, role = auth()
    if not user:
        return redirect("/staff-login")

    q = request.args.get("q", "")
    rows = []
    err = ""
    c = db()
    try:
        if q:
            query = f"SELECT ts,actor,level,action,detail FROM logs WHERE level='INFO' AND (action LIKE '%{q}%' OR detail LIKE '%{q}%')"
        else:
            query = "SELECT ts,actor,level,action,detail FROM logs WHERE level='INFO'"
        rows = c.execute(query).fetchall()
    except Exception as e:
        err = str(e)
    finally:
        c.close()

    err_html = f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#b91c1c;padding:10px 14px;border-radius:var(--r);font-size:13px;margin-bottom:1rem;font-family:monospace">{err}</div>' if err else ""
    rows_html = ""
    for r in rows:
        lvl_cls = "pill-blue" if r[2]=="INFO" else ("pill-amber" if r[2]=="WARN" else "pill-gray")
        rows_html += f"<tr><td style='font-family:monospace;font-size:13px'>{r[0]}</td><td>{r[1]}</td><td><span class='pill {lvl_cls}'>{r[2]}</span></td><td style='font-family:monospace;font-size:13px'>{r[3]}</td><td style='color:var(--s600)'>{r[4]}</td></tr>"

    if not rows and not err:
        rows_html = "<tr><td colspan='5' style='text-align:center;padding:2.5rem;color:var(--s400)'>No entries found.</td></tr>"

    body = sidebar("logs", role, user) + f"""
<main class="main">
  <p class="pg-title">Activity Logs</p>
  <p class="pg-sub">System and staff activity. Filtered to INFO level by default.</p>
  <div class="card-box">
    <form method="GET" style="display:flex;gap:10px;margin-bottom:1.5rem">
      <input name="q" value="{q}" placeholder="Search by action or detail..." style="flex:1;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;font-size:14px;color:var(--ink)">
      <button type="submit" style="padding:10px 24px;background:var(--ink);color:var(--white);border:none;border-radius:var(--r);cursor:pointer;font-size:13px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase">Search</button>
    </form>
    {err_html}
    <table>
      <thead><tr><th>Timestamp</th><th>Actor</th><th>Level</th><th>Action</th><th>Detail</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
</main>"""
    return page("Activity Logs", body, SIDEBAR_CSS)


@app.route("/admin")
def admin_home():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    if role != "admin":
        return redirect("/dashboard")
    body = sidebar("admin-home", role, user) + """
<main class="main">
  <p class="pg-title">Admin Panel</p>
  <p class="pg-sub">Administrative access. Handle with care.</p>
  <div class="stat-grid">
    <div class="stat"><p class="stat-lbl">Staff Accounts</p><p class="stat-val">2</p><p class="stat-note">Active</p></div>
    <div class="stat"><p class="stat-lbl">Log Entries</p><p class="stat-val">12</p><p class="stat-note">Last 24h</p></div>
    <div class="stat"><p class="stat-lbl">System Status</p><p class="stat-val">OK</p><p class="stat-note">All services up</p></div>
    <div class="stat"><p class="stat-lbl">DB Size</p><p class="stat-val">48kb</p><p class="stat-note">SQLite</p></div>
  </div>
  <div class="card-box">
    <p style="font-size:15px;font-weight:600;margin-bottom:6px">Quick Access</p>
    <p style="font-size:14px;color:var(--s600);margin-bottom:1.25rem">Use the Log Analysis tool to audit all system and staff activity including debug-level entries.</p>
    <a href="/admin/logs" style="display:inline-block;padding:10px 24px;background:var(--ink);color:var(--white);font-size:13px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;border-radius:var(--r)">Open Log Analysis</a>
  </div>
</main>"""
    return page("Admin Panel", body, SIDEBAR_CSS)


@app.route("/admin/logs")
def admin_logs():
    user, role = auth()
    if not user:
        return redirect("/staff-login")
    if role != "admin":
        return redirect("/dashboard")

    q = request.args.get("q", "")
    rows = []
    err = ""
    c = db()
    try:
        if q:
            query = f"SELECT ts,actor,level,action,detail FROM logs WHERE action LIKE '%{q}%' OR detail LIKE '%{q}%'"
        else:
            query = "SELECT ts,actor,level,action,detail FROM logs"
        rows = c.execute(query).fetchall()
    except Exception as e:
        err = str(e)
    finally:
        c.close()

    err_html = f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#b91c1c;padding:10px 14px;border-radius:var(--r);font-size:13px;margin-bottom:1rem;font-family:monospace">{err}</div>' if err else ""
    rows_html = ""
    for r in rows:
        lvl_cls = "pill-blue" if r[2]=="INFO" else ("pill-amber" if r[2]=="WARN" else "pill-gray")
        rows_html += f"<tr><td style='font-family:monospace;font-size:13px'>{r[0]}</td><td>{r[1]}</td><td><span class='pill {lvl_cls}'>{r[2]}</span></td><td style='font-family:monospace;font-size:13px'>{r[3]}</td><td style='color:var(--s600)'>{r[4]}</td></tr>"

    if not rows and not err:
        rows_html = "<tr><td colspan='5' style='text-align:center;padding:2.5rem;color:var(--s400)'>No entries found.</td></tr>"

    body = sidebar("admin-logs", role, user) + f"""
<main class="main">
  <p class="pg-title">Log Analysis</p>
  <p class="pg-sub">Full log access including DEBUG and WARN entries. Use search to filter by action or detail field.</p>
  <div class="card-box">
    <form method="GET" style="display:flex;gap:10px;margin-bottom:1.5rem">
      <input name="q" value="{q}" placeholder="Search across all log entries..." style="flex:1;padding:10px 14px;border:1px solid var(--s200);border-radius:var(--r);outline:none;font-size:14px;color:var(--ink)">
      <button type="submit" style="padding:10px 24px;background:var(--ink);color:var(--white);border:none;border-radius:var(--r);cursor:pointer;font-size:13px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase">Search</button>
    </form>
    {err_html}
    <table>
      <thead><tr><th>Timestamp</th><th>Actor</th><th>Level</th><th>Action</th><th>Detail</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
</main>"""
    return page("Log Analysis", body, SIDEBAR_CSS)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


init()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
