import sqlite3
import os
from werkzeug.security import check_password_hash
from flask_wtf.csrf import CSRFProtect
from flask import (
    Flask,
    render_template,
    abort,
    request,
    redirect,
    url_for,
    flash,
    session
)
import os
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "dev-secret-key"
)
csrf = CSRFProtect(app)
ADMIN_USERNAME = os.environ.get(
    "ADMIN_USERNAME",
    "admin"
)

ADMIN_PASSWORD_HASH = os.environ.get(
    "ADMIN_PASSWORD_HASH"
)
def get_db_connection():

    conn = sqlite3.connect("spurti.db")
    conn.row_factory = sqlite3.Row

    return conn

def init_db():

    conn = sqlite3.connect("spurti.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quote_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            company TEXT,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            product TEXT,
            message TEXT,
            status TEXT DEFAULT 'New',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


products_data = {

    # =========================================================
    # HEATING EQUIPMENT
    # =========================================================

    "hot-air-oven": {
        "name": "Hot Air Oven",
        "category": "Heating Equipment",
        "filter": "heating-equipment",
        "image": "hot-air-oven.jpg",
        "description": "Laboratory hot air oven designed for controlled heating, drying and sterilization applications."
    },

    "vacuum-oven": {
        "name": "Vacuum Oven",
        "category": "Heating Equipment",
        "filter": "heating-equipment",
        "image": "vacuum-oven.jpg",
        "description": "Precision vacuum heating equipment designed for laboratory drying and heating applications."
    },

    "muffle-furnace": {
        "name": "Muffle Furnace",
        "category": "Heating Equipment",
        "filter": "heating-equipment",
        "image": "muffle-furnace.jpg",
        "description": "High-temperature laboratory furnace designed for heating and material testing applications."
    },


    # =========================================================
    # WATER TESTING
    # =========================================================

    "cod-reactor": {
        "name": "COD Reactor",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "cod-reactor.jpg",
        "description": "Laboratory COD digestion system designed for water and wastewater analysis."
    },

    "ph-meter": {
        "name": "pH Meter",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "ph-meter.jpg",
        "description": "pH meter suitable for laboratory and field testing applications."
    },

    "online-ph-sensor": {
        "name": "Online pH Sensor",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "online-ph-sensor.jpg",
        "description": "Online pH sensing instrument for continuous monitoring applications."
    },

    "balanced-water-tester": {
        "name": "Balanced Water Tester Kit",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "balanced-water-tester.jpg",
        "description": "Water testing kit designed for routine water quality testing applications."
    },

    "flexitester": {
        "name": "FlexiTester Water Tester",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "flexitester.jpg",
        "description": "Portable manual water testing solution for convenient field measurements."
    },

    "comparator-water-tester": {
        "name": "Comparator Water Tester",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "comparator-water-tester.jpg",
        "description": "Comparator-based instrument designed for routine water quality testing applications."
    },

    "digital-ph-tester-pen": {
        "name": "Digital pH Tester Pen",
        "category": "Water Testing",
        "filter": "water-testing",
        "image": "digital-ph-tester-pen.jpg",
        "description": "Portable digital pH tester suitable for laboratory, field and water testing applications."
    },


    # =========================================================
    # PHOTOMETRY
    # =========================================================

    "ph-chlorine-photometer": {
        "name": "pH Free & Total Chlorine Photometer",
        "category": "Photometry",
        "filter": "photometry",
        "image": "ph-chlorine-photometer.jpg",
        "description": "Photometer for pH, free chlorine and total chlorine measurement in water analysis."
    },

    "primelab-photometer": {
        "name": "PrimeLab 2.0 Ultimate Photometer",
        "category": "Photometry",
        "filter": "photometry",
        "image": "primelab-photometer.jpg",
        "description": "Digital photometer designed for advanced water analysis applications."
    },

    "colour-portable-photometer": {
        "name": "Colour Portable Photometer",
        "category": "Photometry",
        "filter": "photometry",
        "image": "colour-portable-photometer.jpg",
        "description": "Portable photometric instrument designed for laboratory and field measurement applications."
    },

    "poollab-2-photometer": {
        "name": "PoolLab 2.0 Photometer",
        "category": "Photometry",
        "filter": "photometry",
        "image": "poollab-2-photometer.jpg",
        "description": "Digital photometer designed for convenient water analysis and testing applications."
    },

    "primelab-preset-kits": {
        "name": "PrimeLab 2.0 Pre-Set Kits",
        "category": "Photometry",
        "filter": "photometry",
        "image": "primelab-preset-kits.jpg",
        "description": "Pre-set photometry kits designed for water testing and analytical applications."
    },


    # =========================================================
    # BENCHTOP METERS
    # =========================================================

    "pcd100t": {
        "name": "PCD100T Dual-Channel Touch Screen Meter",
        "category": "Benchtop Meters",
        "filter": "benchtop",
        "image": "pcd100t.jpg",
        "description": "Dual-channel touch screen meter designed for laboratory measurement applications."
    },

    "ph100t": {
        "name": "PH100T Benchtop Touch Screen Meter",
        "category": "Benchtop Meters",
        "filter": "benchtop",
        "image": "ph100t.jpg",
        "description": "Benchtop touch screen instrument designed for laboratory pH measurement."
    },

    "ph-mv-conductivity-do-meter": {
        "name": "pH / mV / Conductivity / DO Meter",
        "category": "Benchtop Meters",
        "filter": "benchtop",
        "image": "ph-mv-conductivity-do-meter.jpg",
        "description": "Multi-parameter laboratory meter for pH, mV, conductivity and dissolved oxygen measurement."
    },


    # =========================================================
    # SPECTROPHOTOMETERS
    # =========================================================

    "x8-spectrophotometer": {
        "name": "X8 Series Double Beam UV-Visible Spectrophotometer",
        "category": "Spectrophotometers",
        "filter": "spectrophotometer",
        "image": "x8-spectrophotometer.jpg",
        "description": "Double beam UV-Visible spectrophotometer designed for analytical laboratory applications."
    },

    "atomic-absorption-spectrophotometer": {
        "name": "Atomic Absorption Spectrophotometer",
        "category": "Spectrophotometers",
        "filter": "spectrophotometer",
        "image": "atomic-absorption-spectrophotometer.jpg",
        "description": "Analytical spectrophotometer designed for elemental analysis in laboratory applications."
    },


    # =========================================================
    # CONDUCTIVITY METERS
    # =========================================================

    "portable-conductivity-meter": {
        "name": "Digital Portable Conductivity Meter",
        "category": "Conductivity Meters",
        "filter": "conductivity",
        "image": "portable-conductivity-meter.jpg",
        "description": "Portable digital conductivity meter for laboratory and field measurements."
    },

    "benchtop-conductivity-meter": {
        "name": "Benchtop Conductivity Meter",
        "category": "Conductivity Meters",
        "filter": "conductivity",
        "image": "benchtop-conductivity-meter.jpg",
        "description": "Benchtop conductivity meter designed for laboratory and water analysis applications."
    },


    # =========================================================
    # POOL TESTING
    # =========================================================

    "pool-test-strips": {
        "name": "Pool Test Strips",
        "category": "Pool Testing",
        "filter": "pool-testing",
        "image": "pool-test-strips.jpg",
        "description": "Test strips designed for convenient swimming pool water testing."
    },

    "pool-ph-analyzer": {
        "name": "Pool Automatic pH Analyzer",
        "category": "Pool Testing",
        "filter": "pool-testing",
        "image": "pool-ph-analyzer.jpg",
        "description": "Automatic pH analysis equipment designed for swimming pool water testing."
    },


    # =========================================================
    # ANALYTICAL INSTRUMENTS
    # =========================================================

    "digital-colorimeter": {
        "name": "Digital Colorimeter",
        "category": "Analytical Instruments",
        "filter": "analytical-instruments",
        "image": "colorimeter.jpg",
        "description": "Digital colorimeter designed for accurate colorimetric analysis in laboratory applications."
    },

    "gc-1000": {
        "name": "GC-1000 Series Gas Chromatography",
        "category": "Analytical Instruments",
        "filter": "analytical-instruments",
        "image": "gc-1000.jpg",
        "description": "Gas chromatography system designed for industrial and analytical laboratory applications."
    },

    "toc-analyzer": {
        "name": "Total Organic Carbon Analyzer",
        "category": "Analytical Instruments",
        "filter": "analytical-instruments",
        "image": "toc-analyzer.jpg",
        "description": "Analytical instrument designed for total organic carbon measurement."
    },

    "automatic-polarimeter": {
        "name": "Automatic Polarimeter",
        "category": "Analytical Instruments",
        "filter": "analytical-instruments",
        "image": "automatic-polarimeter.jpg",
        "description": "Automatic polarimeter designed for laboratory analytical applications."
    },

    "bio-sensor-analyzer": {
        "name": "Bio Sensor Analyzer",
        "category": "Analytical Instruments",
        "filter": "analytical-instruments",
        "image": "bio-sensor-analyzer.jpg",
        "description": "Scientific analytical instrument designed for laboratory testing applications."
    },


    # =========================================================
    # LABORATORY EQUIPMENT
    # =========================================================

    "hot-plate": {
        "name": "Hot Plate",
        "category": "Laboratory Equipment",
        "filter": "laboratory-equipment",
        "image": "hot-plate.jpg",
        "description": "Compact laboratory heating equipment designed for routine heating applications."
    },

    "high-speed-centrifuge": {
        "name": "High Speed Refrigerated Centrifuge",
        "category": "Laboratory Equipment",
        "filter": "laboratory-equipment",
        "image": "high-speed-centrifuge.jpg",
        "description": "High-speed refrigerated centrifuge designed for laboratory sample processing."
    },

    "low-speed-centrifuge": {
        "name": "Low Speed Centrifuge",
        "category": "Laboratory Equipment",
        "filter": "laboratory-equipment",
        "image": "low-speed-centrifuge.jpg",
        "description": "Laboratory centrifuge designed for routine sample separation applications."
    },


    # =========================================================
    # SCIENTIFIC INSTRUMENTS
    # =========================================================

    "micro-plate-reader": {
        "name": "Micro Plate Reader",
        "category": "Scientific Instruments",
        "filter": "scientific-instruments",
        "image": "micro-plate-reader.jpg",
        "description": "Microplate reader designed for laboratory analytical, biochemical and testing applications."
    },

    "bio-photometer": {
        "name": "Bio Photometer",
        "category": "Scientific Instruments",
        "filter": "scientific-instruments",
        "image": "bio-photometer.jpg",
        "description": "Laboratory photometric instrument designed for scientific and biochemical analysis."
    },


    # =========================================================
    # MEDICAL LABORATORY
    # =========================================================

    "blood-bank-refrigerator": {
        "name": "Blood Bank Refrigerator",
        "category": "Medical Laboratory",
        "filter": "medical-laboratory",
        "image": "blood-bank-refrigerator.jpg",
        "description": "Temperature-controlled refrigeration equipment designed for blood bank and laboratory applications."
    },

    "blood-cell-counter": {
        "name": "Blood Cell Counter",
        "category": "Medical Laboratory",
        "filter": "medical-laboratory",
        "image": "blood-cell-counter.jpg",
        "description": "Laboratory instrument designed for blood cell counting and medical laboratory applications."
    },


    # =========================================================
    # GAS DETECTION
    # =========================================================

    "portable-multi-gas-detector": {
        "name": "Portable Multi Gas Detector",
        "category": "Gas Detection",
        "filter": "gas-detection",
        "image": "portable-multi-gas-detector.jpg",
        "description": "Portable multi-gas detection instrument designed for industrial monitoring and safety applications."
    }

}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/products")
def products():
    return render_template(
        "products.html",
        products=products_data
    )
@app.route("/gallery")
def gallery():
    return render_template(
        "gallery.html",
        gallery_items=gallery_data
    )

@app.route("/products/<slug>")
def product_detail(slug):

    product = products_data.get(slug)

    if not product:
        abort(404)

    related_products = []

    for related_slug, related_product in products_data.items():

        if (
            related_slug != slug
            and related_product["filter"] == product["filter"]
        ):
            related_products.append({
                "slug": related_slug,
                **related_product
            })

    related_products = related_products[:3]

    return render_template(
        "product_detail.html",
        product=product,
        related_products=related_products
    )

@app.route("/request-quote", methods=["POST"])
def request_quote():

    # Get form data
    name = request.form.get("name", "").strip()
    company = request.form.get("company", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    product = request.form.get("product", "").strip()
    message = request.form.get("message", "").strip()


    # =========================
    # VALIDATION
    # =========================

    if not name:
        flash("Please enter your name.", "danger")
        return redirect(url_for("home") + "#contact")


    if not email:
        flash("Please enter your email address.", "danger")
        return redirect(url_for("home") + "#contact")


    if "@" not in email or "." not in email:
        flash("Please enter a valid email address.", "danger")
        return redirect(url_for("home") + "#contact")


    if not phone:
        flash("Please enter your phone number.", "danger")
        return redirect(url_for("home") + "#contact")


    # Keep only digits for validation
    phone_digits = "".join(
        char for char in phone if char.isdigit()
    )

    if len(phone_digits) < 10 or len(phone_digits) > 15:
        flash("Please enter a valid phone number.", "danger")
        return redirect(url_for("home") + "#contact")


    # =========================
    # SAVE QUOTE
    # =========================

    conn = get_db_connection()

    conn.execute(
    """
    INSERT INTO quote_requests
    (name, company, email, phone, product, message)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        name,
        company,
        email,
        phone,
        product,
        message
    )
)

    conn.commit()
    conn.close()


    flash(
        "Your quote request has been received! We'll get back to you soon.",
        "success"
    )

    return redirect(url_for("home") + "#contact")

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    # Already logged in
    if session.get("admin_logged_in"):
        return redirect(url_for("admin_quotes"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if (
    username == ADMIN_USERNAME
    and ADMIN_PASSWORD_HASH
    and check_password_hash(
        ADMIN_PASSWORD_HASH,
        password
    )
):

            session["admin_logged_in"] = True

            flash("Welcome back!", "success")

            return redirect(url_for("admin_quotes"))

        flash("Invalid username or password.", "danger")

    return render_template("admin_login.html")

@app.route("/admin/logout")
def admin_logout():

    session.pop("admin_logged_in", None)

    flash("You have been logged out.", "success")

    return redirect(url_for("admin_login"))

@app.route("/admin/quotes")
def admin_quotes():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    conn = sqlite3.connect("spurti.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    # Get all quote requests
    cursor.execute("""
        SELECT *
        FROM quote_requests
        ORDER BY created_at DESC
    """)

    quotes = cursor.fetchall()


    # Dashboard statistics
    cursor.execute("""
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN status = 'New' THEN 1 ELSE 0 END) AS new_count,
            SUM(CASE WHEN status = 'Contacted' THEN 1 ELSE 0 END) AS contacted_count,
            SUM(CASE WHEN status = 'Closed' THEN 1 ELSE 0 END) AS closed_count
        FROM quote_requests
    """)

    stats = cursor.fetchone()

    conn.close()

    return render_template(
        "admin_quotes.html",
        quotes=quotes,
        stats=stats
    )
@app.route("/admin/quotes/<int:quote_id>")
def admin_quote_detail(quote_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    conn = sqlite3.connect("spurti.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM quote_requests
        WHERE id = ?
        """,
        (quote_id,)
    )

    quote = cursor.fetchone()

    conn.close()

    if quote is None:
        abort(404)

    return render_template(
        "admin_quote_detail.html",
        quote=quote
    )

@app.route(
    "/admin/quotes/<int:quote_id>/status",
    methods=["POST"]
)
def update_quote_status(quote_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    status = request.form.get("status")

    allowed_statuses = [
        "New",
        "Contacted",
        "Closed"
    ]

    if status not in allowed_statuses:

        flash("Invalid quote status.", "danger")

        return redirect(
            url_for(
                "admin_quote_detail",
                quote_id=quote_id
            )
        )

    conn = sqlite3.connect("spurti.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE quote_requests
        SET status = ?
        WHERE id = ?
        """,
        (status, quote_id)
    )

    conn.commit()
    conn.close()

    flash(
        f"Quote marked as {status}.",
        "success"
    )

    return redirect(
        url_for(
            "admin_quote_detail",
            quote_id=quote_id
        )
    )

gallery_data = [

    {
        "title": "Laboratory Instruments",
        "category": "Products",
        "filter": "products",
        "image": "product-1.jpg"
    },

    {
        "title": "Heating Equipment",
        "category": "Products",
        "filter": "products",
        "image": "product-2.jpg"
    },

    {
        "title": "Equipment Installation",
        "category": "Installations",
        "filter": "installations",
        "image": "installation-1.jpg"
    },

    {
        "title": "Technical Support",
        "category": "Installations",
        "filter": "installations",
        "image": "installation-2.jpg"
    },

    {
        "title": "Industry Events",
        "category": "Events",
        "filter": "events",
        "image": "event-1.jpg"
    },

    {
        "title": "Spurti Technologies",
        "category": "Company",
        "filter": "company",
        "image": "company-1.jpg"
    }

]

if __name__ == "__main__":
    
    init_db()
    app.run(debug=True)