import datetime as dt

import requests
import streamlit as st


st.set_page_config(
    page_title="CareBridge | Healthcare, within reach",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://127.0.0.1:8000"
PAGES = [
    "Home",
    "Find doctors",
    "Online consultation",
    "Lab tests",
    "Pharmacy",
    "My appointments",
    "Health records",
    "My health",
    "Cart & orders",
    "Help & support",
]

DOCTORS = [
    {"name": "Dr. Maya Shah", "specialty": "General Physician", "experience": "12 years experience", "rating": "4.9", "fee": 599, "mode": "Video & in-clinic", "initials": "MS", "color": "#DDF3EF"},
    {"name": "Dr. Rohan Mehta", "specialty": "Cardiologist", "experience": "15 years experience", "rating": "4.8", "fee": 899, "mode": "Video & in-clinic", "initials": "RM", "color": "#E8EAFE"},
    {"name": "Dr. Aisha Kapoor", "specialty": "Dermatologist", "experience": "9 years experience", "rating": "4.9", "fee": 699, "mode": "Video consultation", "initials": "AK", "color": "#FFF0E1"},
    {"name": "Dr. Kabir Nair", "specialty": "Orthopedist", "experience": "11 years experience", "rating": "4.7", "fee": 749, "mode": "Video & in-clinic", "initials": "KN", "color": "#FCE8EF"},
    {"name": "Dr. Neha Iyer", "specialty": "Pediatrician", "experience": "10 years experience", "rating": "4.9", "fee": 649, "mode": "Video consultation", "initials": "NI", "color": "#E7F2FF"},
    {"name": "Dr. Arjun Rao", "specialty": "Psychiatrist", "experience": "13 years experience", "rating": "4.8", "fee": 999, "mode": "Video consultation", "initials": "AR", "color": "#F3EBFF"},
]

LAB_TESTS = [
    {"name": "Complete Blood Count (CBC)", "category": "Routine", "description": "A broad overview of blood cell counts.", "price": 399, "tag": "Popular"},
    {"name": "Thyroid Profile", "category": "Routine", "description": "Common thyroid hormone measurements.", "price": 699, "tag": "Popular"},
    {"name": "HbA1c", "category": "Diabetes care", "description": "A clinician-ordered measure of average blood sugar.", "price": 499, "tag": "At-home"},
    {"name": "Lipid Profile", "category": "Heart health", "description": "Cholesterol and triglyceride measurements.", "price": 599, "tag": "At-home"},
    {"name": "Vitamin D", "category": "Wellness", "description": "Measures the level of vitamin D in blood.", "price": 799, "tag": "At-home"},
    {"name": "Liver Function Test", "category": "Routine", "description": "A group of blood tests for liver health.", "price": 649, "tag": "At-home"},
]

PHARMACY_ITEMS = [
    {"name": "Digital thermometer", "category": "Devices", "description": "Contact-free temperature checks.", "price": 499, "label": "Health device"},
    {"name": "First-aid kit", "category": "Essentials", "description": "A compact home first-aid essential.", "price": 349, "label": "Everyday care"},
    {"name": "Reusable hot & cold pack", "category": "Essentials", "description": "Reusable comfort pack for home use.", "price": 249, "label": "Everyday care"},
    {"name": "Pulse oximeter", "category": "Devices", "description": "Personal fingertip oxygen monitor.", "price": 1199, "label": "Health device"},
]

for key, default in {
    "token": None,
    "patient": None,
    "active_page": "Home",
    "appointments": [],
    "cart": [],
    "orders": [],
    "reports": [],
    "vitals": [],
    "care_tasks": [
        {"label": "Take a short movement break", "done": False},
        {"label": "Drink a glass of water", "done": False},
        {"label": "Review your next appointment", "done": False},
    ],
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root {
  --ink:#173B43; --muted:#6D8389; --teal:#087F8C; --green:#21A58B;
  --line:#E4EDEF; --canvas:#F4F8F8; --white:#FFFFFF;
}
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:var(--canvas); color:var(--ink); }
section[data-testid="stSidebar"] { background:#FFFFFF; border-right:1px solid var(--line); }
section[data-testid="stSidebar"] > div { padding-top:1.4rem; }
.brand { color:var(--ink); font-family:'Manrope',sans-serif; font-size:25px; font-weight:800; letter-spacing:-1px; }
.brand span { color:var(--teal); }
.eyebrow { color:var(--teal); font-weight:700; font-size:12px; letter-spacing:1.4px; text-transform:uppercase; }
.hero {
  background:linear-gradient(112deg,#0C6975 0%,#078C8B 53%,#42B797 100%);
  border-radius:22px; color:white; padding:31px 35px; margin:4px 0 23px;
  box-shadow:0 12px 30px rgba(8,127,140,.13);
}
.hero h1,.hero h2,.hero p { color:white; margin:0; }
.hero h1 { font-family:'Manrope',sans-serif; font-size:34px; line-height:1.2; letter-spacing:-1px; }
.hero p { opacity:.9; margin-top:9px; font-size:15px; }
.hero-chip { display:inline-block; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.25); padding:7px 12px; border-radius:20px; font-size:12px; margin-top:16px; }
.section-title { font-family:'Manrope',sans-serif; font-size:22px; font-weight:800; color:var(--ink); letter-spacing:-.4px; margin:16px 0 3px; }
.section-sub { color:var(--muted); font-size:14px; margin:0 0 16px; }
.service-card,.doctor-card,.info-card {
  background:white; border:1px solid var(--line); border-radius:16px; padding:18px;
  box-shadow:0 5px 20px rgba(23,59,67,.035); min-height:125px;
}
.service-icon { width:43px; height:43px; border-radius:13px; display:flex; align-items:center; justify-content:center; font-size:22px; background:#E7F5F3; margin-bottom:13px; }
.service-title { font-family:'Manrope',sans-serif; font-size:15px; font-weight:800; color:var(--ink); }
.service-copy { color:var(--muted); font-size:12px; margin-top:3px; line-height:1.45; }
.doctor-card { min-height:205px; padding:19px; }
.doctor-name { font-family:'Manrope',sans-serif; color:var(--ink); font-size:17px; font-weight:800; }
.doctor-meta { color:var(--muted); font-size:13px; line-height:1.7; }
.avatar { width:54px;height:54px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:17px;font-weight:800;color:#24646A; }
.pill { display:inline-block; background:#EAF6F3; color:#167665; border-radius:20px; padding:5px 10px; font-size:11px; font-weight:700; }
.demo-note { border:1px solid #F3D69A; background:#FFF9E9; border-radius:11px; padding:10px 13px; color:#715A28; font-size:12px; margin-bottom:17px; }
.mini-stat { background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px; }
.mini-stat-label { font-size:12px;color:var(--muted); }
.mini-stat-value { font-family:'Manrope',sans-serif;font-size:25px;font-weight:800;color:var(--ink);margin-top:5px; }
.emergency { border:1px solid #F3CECA;background:#FFF3F1;border-radius:13px;padding:14px;color:#8C3A35;font-size:13px; }
.stButton > button { border-radius:10px; min-height:40px; font-weight:600; border-color:#D7E4E6; }
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] { background:var(--teal);color:white;border-color:var(--teal); }
.stButton > button:hover { border-color:var(--teal);color:var(--teal); }
div[data-testid="stSidebar"] .stRadio label { font-size:14px; padding:2px 0; }
.stTextInput input,.stSelectbox div[data-baseweb="select"],.stDateInput input,.stTimeInput input { border-radius:10px; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line); border-radius:14px; background:white; }
footer { visibility:hidden; }
@media(max-width:750px) { .hero {padding:23px;} .hero h1 {font-size:27px;} }
</style>
""",
    unsafe_allow_html=True,
)


def money(amount):
    return f"₹{amount:,.0f}"


def go_to(page):
    st.session_state.active_page = page
    st.rerun()


def section_heading(title, subtitle=""):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)


def add_to_cart(kind, product, price, item_id):
    existing = next((item for item in st.session_state.cart if item["id"] == item_id), None)
    if existing:
        existing["quantity"] += 1
    else:
        st.session_state.cart.append({
            "id": item_id,
            "kind": kind,
            "name": product,
            "price": price,
            "quantity": 1,
        })
    st.toast(f"{product} added to your cart")


def request_appointment(doctor, specialty, mode):
    st.session_state.appointments.insert(0, {
        "id": f"appt-{len(st.session_state.appointments) + 1}",
        "doctor": doctor,
        "specialty": specialty,
        "mode": mode,
        "date": (dt.date.today() + dt.timedelta(days=2)).strftime("%b %d, %Y"),
        "time": "10:30 AM",
        "status": "Request received",
    })
    st.session_state.active_page = "My appointments"
    st.rerun()


def home_page(patient):
    name = patient.get("name", "there").split()[0] if patient else "there"
    st.markdown(
        f"""
        <div class="hero">
          <div class="eyebrow" style="color:#D9FFEF;">CARE THAT CONNECTS</div>
          <h1>Good care starts with<br>feeling at home, {name}.</h1>
          <p>Doctors, diagnostics, and everyday health support — all in one place.</p>
          <span class="hero-chip">A little easier. A little closer. CareBridge.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    location_col, search_col = st.columns([0.85, 2.15])
    with location_col:
        st.selectbox("Your city", ["Choose your city", "Bengaluru", "Chennai", "Delhi NCR", "Hyderabad", "Mumbai", "Pune"], key="home_city")
    with search_col:
        st.text_input("Search care", placeholder="Search doctors, specialties, tests or health essentials", key="global_search")

    section_heading("How can we help today?", "Choose a service to get started.")
    service_rows = [
        ("Find a doctor", "Browse specialists and request a visit.", "👩‍⚕️", "Find doctors"),
        ("Talk to a doctor", "Connect with a clinician online.", "💬", "Online consultation"),
        ("Book lab tests", "Explore tests and at-home collection.", "🧪", "Lab tests"),
        ("Health essentials", "Browse devices and care essentials.", "🛍️", "Pharmacy"),
    ]
    cols = st.columns(4)
    for column, (title, copy, icon, target) in zip(cols, service_rows):
        with column:
            st.markdown(f'<div class="service-card"><div class="service-icon">{icon}</div><div class="service-title">{title}</div><div class="service-copy">{copy}</div></div>', unsafe_allow_html=True)
            if st.button("Explore", key=f"home_service_{target}", use_container_width=True):
                go_to(target)

    left, right = st.columns([1.5, 1], gap="large")
    with left:
        section_heading("Doctors patients come back to", "Meet trusted specialists across common care needs.")
        for index, doctor in enumerate(DOCTORS[:3]):
            with st.container(border=True):
                avatar_col, text_col, action_col = st.columns([.55, 1.65, .8])
                with avatar_col:
                    st.markdown(f'<div class="avatar" style="background:{doctor["color"]}">{doctor["initials"]}</div>', unsafe_allow_html=True)
                with text_col:
                    st.markdown(f'<div class="doctor-name">{doctor["name"]}</div><div class="doctor-meta">{doctor["specialty"]}<br>{doctor["experience"]} · ★ {doctor["rating"]}<br>Consultation from {money(doctor["fee"])}</div>', unsafe_allow_html=True)
                with action_col:
                    st.write("")
                    if st.button("View doctor", key=f"home_doctor_{index}", use_container_width=True):
                        go_to("Find doctors")

    with right:
        section_heading("Your care, in one place")
        st.markdown('<div class="info-card"><div class="eyebrow">YOUR HEALTH SPACE</div><h3 style="margin:8px 0 5px;color:#173B43;">Stay on top of what matters</h3><div class="doctor-meta">Your appointments, reports and wellness notes are easier to find when they live together.</div></div>', unsafe_allow_html=True)
        if st.button("Open my health space", use_container_width=True):
            go_to("My health")
        st.write("")
        st.markdown('<div class="emergency"><strong>Urgent or life-threatening emergency?</strong><br>Call your local emergency number or go to the nearest emergency department. This portal is not an emergency service.</div>', unsafe_allow_html=True)

    section_heading("Explore popular tests", "Tests shown here are examples. Follow your clinician’s advice on testing.")
    test_cols = st.columns(3)
    for index, test in enumerate(LAB_TESTS[:3]):
        with test_cols[index]:
            with st.container(border=True):
                st.markdown(f"**{test['name']}**")
                st.caption(test["description"])
                st.write(f"From **{money(test['price'])}**")
                if st.button("View test", key=f"home_test_{index}", use_container_width=True):
                    go_to("Lab tests")


def doctors_page():
    section_heading("Find the right doctor", "Explore specialists and choose a visit that works for you.")
    query = st.text_input("Search by doctor or specialty", placeholder="Try cardiology, skin, children…", key="doctor_query")
    filter_col, sort_col = st.columns(2)
    specialties = ["All specialties"] + sorted(set(doc["specialty"] for doc in DOCTORS))
    with filter_col:
        specialty = st.selectbox("Specialty", specialties, key="doctor_specialty")
    with sort_col:
        sort = st.selectbox("Sort by", ["Recommended", "Highest rated", "Consultation fee: low to high"], key="doctor_sort")

    doctors = DOCTORS[:]
    if specialty != "All specialties":
        doctors = [doc for doc in doctors if doc["specialty"] == specialty]
    if query:
        doctors = [doc for doc in doctors if query.lower() in f"{doc['name']} {doc['specialty']}".lower()]
    if sort == "Highest rated":
        doctors.sort(key=lambda doc: float(doc["rating"]), reverse=True)
    elif sort == "Consultation fee: low to high":
        doctors.sort(key=lambda doc: doc["fee"])

    if not doctors:
        st.info("No doctors match those filters. Try another specialty or search.")
    for start in range(0, len(doctors), 2):
        cols = st.columns(2)
        for col, doc in zip(cols, doctors[start:start + 2]):
            with col:
                st.markdown(f'<div class="doctor-card"><div style="display:flex;gap:14px;align-items:center;"><div class="avatar" style="background:{doc["color"]}">{doc["initials"]}</div><div><div class="doctor-name">{doc["name"]}</div><div class="doctor-meta">{doc["specialty"]}</div></div></div><div class="doctor-meta" style="margin:13px 0;">★ {doc["rating"]} · {doc["experience"]}<br>{doc["mode"]}</div><span class="pill">Consultation from {money(doc["fee"])}</span></div>', unsafe_allow_html=True)
                mode = st.selectbox("Visit type", ["Video consultation", "In-clinic visit"], key=f"doctor_mode_{doc['initials']}")
                if st.button("Request appointment", key=f"doctor_book_{doc['initials']}", type="primary", use_container_width=True):
                    request_appointment(doc["name"], doc["specialty"], mode)


def consultation_page():
    section_heading("Online consultation", "Request a convenient video visit with a licensed clinician.")
    st.markdown('<div class="demo-note">A request in this preview is stored only for this browser session. Video calling, clinical triage and provider availability require backend integrations.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        with st.form("consultation_request"):
            col1, col2 = st.columns(2)
            with col1:
                specialty = st.selectbox("What kind of care are you looking for?", sorted(set(doc["specialty"] for doc in DOCTORS)), key="consult_specialty")
                visit_date = st.date_input("Preferred date", value=dt.date.today() + dt.timedelta(days=1), min_value=dt.date.today(), key="consult_date")
            with col2:
                preferred_doctor = st.selectbox("Preferred doctor", ["Any available doctor"] + [doc["name"] for doc in DOCTORS if doc["specialty"] == st.session_state.get("consult_specialty", DOCTORS[0]["specialty"])], key="consult_doctor")
                time = st.selectbox("Preferred time", ["Morning · 9 AM–12 PM", "Afternoon · 12–4 PM", "Evening · 4–8 PM"], key="consult_time")
            concern = st.text_area("Briefly describe what you need help with", max_chars=500, key="consult_concern")
            consent = st.checkbox("I understand this request does not replace emergency care.", key="consult_consent")
            if st.form_submit_button("Request a video visit", type="primary"):
                if not concern.strip():
                    st.error("Please add a brief reason for your visit.")
                elif not consent:
                    st.error("Please confirm the emergency-care notice.")
                else:
                    doctor = preferred_doctor if preferred_doctor != "Any available doctor" else f"{specialty} care team"
                    st.session_state.appointments.insert(0, {
                        "id": f"consult-{len(st.session_state.appointments) + 1}",
                        "doctor": doctor,
                        "specialty": specialty,
                        "mode": "Video consultation",
                        "date": visit_date.strftime("%b %d, %Y"),
                        "time": time,
                        "status": "Request received",
                    })
                    st.success("Your demo request is ready. A real appointment requires the backend scheduling integration.")
    st.write("")
    st.info("If you may be experiencing a medical emergency, call your local emergency number now instead of submitting a consultation request.")


def lab_tests_page():
    section_heading("Lab tests & diagnostics", "Explore common tests. Confirm any test with your healthcare professional.")
    st.markdown('<div class="demo-note">Prices and availability are illustrative demo content. No real test has been booked and no specimen will be collected.</div>', unsafe_allow_html=True)
    q_col, category_col = st.columns([1.5, 1])
    with q_col:
        query = st.text_input("Search tests", placeholder="Search a test or panel", key="lab_query")
    with category_col:
        categories = ["All categories"] + sorted(set(test["category"] for test in LAB_TESTS))
        category = st.selectbox("Category", categories, key="lab_category")
    tests = [test for test in LAB_TESTS if (not query or query.lower() in f"{test['name']} {test['description']}".lower()) and (category == "All categories" or test["category"] == category)]
    cols = st.columns(3)
    for index, test in enumerate(tests):
        with cols[index % 3]:
            with st.container(border=True):
                st.markdown(f'<span class="pill">{test["tag"]}</span>', unsafe_allow_html=True)
                st.markdown(f"### {test['name']}")
                st.caption(test["description"])
                st.caption(f"Category: {test['category']}")
                st.markdown(f"**From {money(test['price'])}**")
                if st.button("Add test to cart", key=f"add_test_{index}_{test['name']}", use_container_width=True):
                    add_to_cart("Lab test", test["name"], test["price"], f"test:{test['name']}")
    if not tests:
        st.info("No tests match that search.")
    if st.session_state.cart and st.button(f"Review cart · {len(st.session_state.cart)} item(s)", type="primary"):
        go_to("Cart & orders")


def pharmacy_page():
    section_heading("Health essentials", "Browse home-care devices and everyday wellness essentials.")
    st.markdown('<div class="demo-note">Demo catalogue only. Prescription medicines are not offered here. Always use medicines only as prescribed by a qualified professional.</div>', unsafe_allow_html=True)
    category = st.selectbox("Browse category", ["All essentials", "Devices", "Essentials"], key="pharmacy_category")
    items = PHARMACY_ITEMS if category == "All essentials" else [item for item in PHARMACY_ITEMS if item["category"] == category]
    cols = st.columns(4)
    for index, item in enumerate(items):
        with cols[index % 4]:
            with st.container(border=True):
                st.markdown(f'<div class="service-icon">{"🩺" if item["category"] == "Devices" else "🧰"}</div><div class="doctor-name">{item["name"]}</div>', unsafe_allow_html=True)
                st.caption(item["description"])
                st.caption(item["label"])
                st.markdown(f"**{money(item['price'])}**")
                if st.button("Add to cart", key=f"pharmacy_{index}_{item['name']}", use_container_width=True):
                    add_to_cart("Health essential", item["name"], item["price"], f"item:{item['name']}")
    if st.session_state.cart and st.button(f"Review cart · {len(st.session_state.cart)} item(s)", type="primary"):
        go_to("Cart & orders")


def appointments_page():
    section_heading("My appointments", "Review your requests and manage upcoming care.")
    if not st.session_state.appointments:
        st.info("No appointments yet. Find a doctor or request an online consultation to get started.")
        if st.button("Find a doctor", type="primary"):
            go_to("Find doctors")
        return
    for index, appointment in enumerate(st.session_state.appointments):
        with st.container(border=True):
            col1, col2, col3 = st.columns([1.6, 1, .7])
            with col1:
                st.markdown(f"**{appointment['doctor']}**")
                st.caption(f"{appointment['specialty']} · {appointment['mode']}")
            with col2:
                st.write(f"📅 {appointment['date']}")
                st.caption(appointment["time"])
            with col3:
                st.markdown(f'<span class="pill">{appointment["status"]}</span>', unsafe_allow_html=True)
                if st.button("Cancel request", key=f"cancel_appointment_{appointment['id']}"):
                    st.session_state.appointments.pop(index)
                    st.rerun()
    st.caption("In this frontend preview, appointment requests are stored in session state only.")


def records_page():
    section_heading("Health records", "Keep your documents together and ready for your next visit.")
    st.markdown('<div class="demo-note">Uploaded files are held only for this session and are not sent to a server. Avoid uploading real sensitive health information to this demo.</div>', unsafe_allow_html=True)
    uploads = st.file_uploader("Add a report or health document", type=["pdf", "png", "jpg", "jpeg"], accept_multiple_files=True, key="record_upload")
    if uploads:
        for file in uploads:
            if file.name not in [record["name"] for record in st.session_state.reports]:
                st.session_state.reports.insert(0, {
                    "name": file.name,
                    "date": dt.date.today().strftime("%b %d, %Y"),
                    "type": file.type or "Document",
                    "size": file.size,
                })
    if not st.session_state.reports:
        st.markdown('<div class="info-card"><h3 style="color:#173B43;">Your records start here</h3><p style="color:#6D8389;">Add a report to keep a simple list in this preview. A production service needs secure storage, access controls and retention rules.</p></div>', unsafe_allow_html=True)
    else:
        for index, record in enumerate(st.session_state.reports):
            with st.container(border=True):
                c1, c2, c3 = st.columns([1.4, .7, .35])
                with c1:
                    st.markdown(f"📄 **{record['name']}**")
                    st.caption(record.get("type", "Document"))
                with c2:
                    st.write(record["date"])
                with c3:
                    if st.button("Remove", key=f"remove_record_{index}"):
                        st.session_state.reports.pop(index)
                        st.rerun()


def health_page():
    section_heading("My health", "A simple space for personal wellness notes and trends.")
    st.markdown('<div class="demo-note">Vitals are entered by you and shown as-is. They are not interpreted, verified, or monitored by a clinician in this preview.</div>', unsafe_allow_html=True)
    summary_cols = st.columns(3)
    for col, title, value in zip(summary_cols, ["Appointments", "Saved records", "Cart items"], [len(st.session_state.appointments), len(st.session_state.reports), sum(x["quantity"] for x in st.session_state.cart)]):
        with col:
            st.markdown(f'<div class="mini-stat"><div class="mini-stat-label">{title}</div><div class="mini-stat-value">{value}</div></div>', unsafe_allow_html=True)

    left, right = st.columns([1.2, 1])
    with left:
        section_heading("Log a wellness reading")
        with st.form("vitals_form"):
            metric = st.selectbox("Reading", ["Blood pressure (systolic)", "Heart rate", "Weight", "Blood glucose"])
            unit_options = {
                "Blood pressure (systolic)": "mmHg",
                "Heart rate": "bpm",
                "Weight": "kg",
                "Blood glucose": "mg/dL",
            }
            unit = unit_options[metric]
            value = st.number_input(f"Value ({unit})", min_value=0.0, max_value=1000.0, value=0.0, step=1.0)
            if st.form_submit_button("Save reading", type="primary"):
                if value <= 0:
                    st.error("Enter a value greater than zero.")
                else:
                    st.session_state.vitals.append({
                        "metric": metric,
                        "value": value,
                        "unit": unit,
                        "date": dt.datetime.now().strftime("%b %d · %I:%M %p"),
                    })
                    st.success("Reading saved for this session.")
    with right:
        section_heading("Small steps, steady care")
        done_count = sum(task["done"] for task in st.session_state.care_tasks)
        st.progress(done_count / len(st.session_state.care_tasks), text=f"{done_count} of {len(st.session_state.care_tasks)} wellness reminders checked")
        for index, task in enumerate(st.session_state.care_tasks):
            st.session_state.care_tasks[index]["done"] = st.checkbox(task["label"], value=task["done"], key=f"wellness_{index}")

    if st.session_state.vitals:
        section_heading("Your recent readings")
        st.dataframe(
            [{"Reading": row["metric"], "Value": f"{row['value']:g} {row['unit']}", "Recorded": row["date"]} for row in reversed(st.session_state.vitals)],
            use_container_width=True,
            hide_index=True,
        )


def cart_page(patient):
    section_heading("Cart & orders", "Review your selected services before continuing.")
    if st.session_state.cart:
        for index, item in enumerate(st.session_state.cart):
            col1, col2, col3, col4 = st.columns([1.4, .6, .6, .4])
            with col1:
                st.markdown(f"**{item['name']}**")
                st.caption(item["kind"])
            with col2:
                st.write(money(item["price"]))
            with col3:
                quantity = st.number_input("Qty", min_value=1, max_value=10, value=item["quantity"], key=f"cart_qty_{item['id']}")
                item["quantity"] = quantity
            with col4:
                st.write("")
                if st.button("Remove", key=f"cart_remove_{index}"):
                    st.session_state.cart.pop(index)
                    st.rerun()
        total = sum(item["price"] * item["quantity"] for item in st.session_state.cart)
        st.divider()
        st.markdown(f"### Estimated total: {money(total)}")
        with st.form("checkout_form"):
            address = st.text_area("Delivery / collection address", value=patient.get("address", ""), placeholder="Add your preferred address")
            payment = st.selectbox("Payment preference", ["Pay online (integration required)", "Pay at service (if available)"])
            acknowledged = st.checkbox("I understand this demo does not process a payment or confirm a real service.")
            if st.form_submit_button("Place demo request", type="primary"):
                if not address.strip():
                    st.error("Please add an address.")
                elif not acknowledged:
                    st.error("Please acknowledge the demo notice.")
                else:
                    st.session_state.orders.insert(0, {
                        "reference": f"CB-{dt.datetime.now().strftime('%y%m%d%H%M%S')}",
                        "items": st.session_state.cart[:],
                        "total": total,
                        "date": dt.date.today().strftime("%b %d, %Y"),
                        "status": "Demo request received",
                        "payment": payment,
                    })
                    st.session_state.cart = []
                    st.success("Demo request created. No payment was taken and no service is booked.")
                    st.rerun()
    else:
        st.info("Your cart is empty. Browse lab tests or health essentials to add an item.")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Browse lab tests", use_container_width=True):
                go_to("Lab tests")
        with c2:
            if st.button("Browse health essentials", use_container_width=True):
                go_to("Pharmacy")

    section_heading("Recent orders")
    if not st.session_state.orders:
        st.caption("Your demo orders will appear here.")
    for order in st.session_state.orders:
        with st.container(border=True):
            st.markdown(f"**{order['reference']}** · {order['status']}")
            st.caption(f"{order['date']} · {len(order['items'])} item(s) · {money(order['total'])}")


def support_page():
    section_heading("Help & support", "Find answers and learn how CareBridge can support your care.")
    with st.expander("How do I request an appointment?"):
        st.write("Open Find doctors or Online consultation, choose the care type, and submit a request. The preview stores it in this session; confirmation needs a connected scheduling service.")
    with st.expander("Can I use the portal for an emergency?"):
        st.write("No. CareBridge is not an emergency service. Call your local emergency number or go to the nearest emergency department for urgent or life-threatening symptoms.")
    with st.expander("Are the doctor profiles, prices and health readings real?"):
        st.write("No. This frontend preview uses fictional sample listings, illustrative prices, and session-only data. Connect trusted backend data sources before launch.")
    with st.expander("Are my records saved securely?"):
        st.write("Not in this preview. Uploaded files are not sent to a server, and app state is temporary. Real health records require secure backend storage, access controls, consent and retention policies.")
    st.write("")
    with st.container(border=True):
        st.markdown("### Still need help?")
        with st.form("support_form"):
            email = st.text_input("Email address")
            topic = st.selectbox("Topic", ["Appointments", "Lab tests", "Orders", "Account and privacy", "Other"])
            message = st.text_area("How can we help?")
            if st.form_submit_button("Send support request", type="primary"):
                if not email or not message:
                    st.error("Add your email and a short message.")
                else:
                    st.success("Support form validated. Connect a backend support endpoint to submit it.")


def login_page():
    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.15, .85], gap="large")
    with left:
        st.markdown(
            """
            <div class="hero" style="min-height:440px;padding:38px;">
              <div class="eyebrow" style="color:#D9FFEF;">WELCOME TO CAREBRIDGE</div>
              <h1 style="font-size:40px;margin-top:12px;">Your health journey,<br>all in one place.</h1>
              <p style="max-width:470px;margin-top:14px;">Discover doctors, request consultations, explore diagnostics and keep your health information close.</p>
              <span class="hero-chip">A connected care experience, built around you.</span>
              <div style="margin-top:74px;font-size:13px;opacity:.85;">DOCTORS&nbsp;&nbsp; · &nbsp;&nbsp;DIAGNOSTICS&nbsp;&nbsp; · &nbsp;&nbsp;EVERYDAY CARE</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        with st.container(border=True):
            st.markdown("## Welcome back")
            st.caption("Sign in to your CareBridge account")
            with st.form("login_form"):
                email = st.text_input("Email address", placeholder="you@example.com")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                remember = st.checkbox("Remember me on this device")
                submitted = st.form_submit_button("Sign in", type="primary", use_container_width=True)
                if submitted:
                    if not email or not password:
                        st.warning("Enter both email and password.")
                    else:
                        try:
                            response = requests.post(
                                f"{API_URL}/login",
                                json={"email": email, "password": password},
                                timeout=8,
                            )
                            if response.status_code == 200:
                                data = response.json()
                                st.session_state.token = data.get("access_token", "connected")
                                st.session_state.patient = data.get("patient") or {
                                    "name": email.split("@")[0].replace(".", " ").title(),
                                    "email": email,
                                }
                                st.rerun()
                            else:
                                st.error("We could not sign you in. Check your details and try again.")
                        except requests.RequestException:
                            st.error("Could not reach the sign-in service. You can still explore the demo.")
            if st.button("Explore the demo", use_container_width=True):
                st.session_state.token = "demo-session"
                st.session_state.patient = {
                    "name": "Aakanksha Mourya",
                    "email": "demo@carebridge.local",
                    "blood_group": "Not provided",
                }
                st.rerun()
            with st.expander("New to CareBridge? Create an account"):
                with st.form("register_form"):
                    name = st.text_input("Full name", key="register_name")
                    register_email = st.text_input("Email", key="register_email")
                    register_password = st.text_input("Create password", type="password", key="register_password")
                    consent = st.checkbox("I agree to the privacy notice and data processing.", key="register_consent")
                    register = st.form_submit_button("Continue")
                    if register:
                        if not name or not register_email or not consent:
                            st.error("Complete the required fields and consent.")
                        elif len(register_password) < 8:
                            st.error("Use a password of at least 8 characters.")
                        else:
                            st.info("Registration form validated. Connect your backend registration endpoint to create an account.")
    st.caption("CareBridge is a frontend preview. Do not enter real health information in demo mode.")


def app_shell():
    patient = st.session_state.patient
    with st.sidebar:
        st.markdown('<div class="brand">Care<span>Bridge</span></div>', unsafe_allow_html=True)
        st.caption("Healthcare, within reach")
        st.divider()
        if patient:
            st.markdown(f"**{patient.get('name', 'Patient')}**")
            st.caption(patient.get("email", ""))
        active = st.radio("Explore", PAGES, key="active_page", label_visibility="collapsed")
        st.divider()
        item_count = sum(item["quantity"] for item in st.session_state.cart)
        if st.button(f"🛒  Cart & orders  ·  {item_count}", use_container_width=True):
            go_to("Cart & orders")
        st.markdown(
            '<div class="emergency"><strong>Need urgent help?</strong><br>Call your local emergency number.</div>',
            unsafe_allow_html=True,
        )
        if patient and st.button("Sign out", use_container_width=True):
            st.session_state.token = None
            st.session_state.patient = None
            st.session_state.active_page = "Home"
            st.rerun()

    if st.session_state.token == "demo-session":
        st.markdown('<div class="demo-note">DEMO PREVIEW · Listings, prices and profile data are examples. Requests and uploads stay in temporary session state; no payment or booking is completed.</div>', unsafe_allow_html=True)
    if active == "Home":
        home_page(patient)
    elif active == "Find doctors":
        doctors_page()
    elif active == "Online consultation":
        consultation_page()
    elif active == "Lab tests":
        lab_tests_page()
    elif active == "Pharmacy":
        pharmacy_page()
    elif active == "My appointments":
        appointments_page()
    elif active == "Health records":
        records_page()
    elif active == "My health":
        health_page()
    elif active == "Cart & orders":
        cart_page(patient or {})
    else:
        support_page()


if st.session_state.token:
    app_shell()
else:
    login_page()
