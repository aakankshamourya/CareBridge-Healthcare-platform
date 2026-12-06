import datetime as dt

import requests
import streamlit as st


st.set_page_config(
    page_title="CareBridge | Patient Portal",
    page_icon="health",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://127.0.0.1:8000"

for key, default in {
    "token": None,
    "patient": None,
    "appointments": [
        {"date": "Dec 09, 2026", "time": "10:30 AM", "doctor": "Dr. Maya Shah", "specialty": "General Physician", "status": "Confirmed"},
        {"date": "Dec 18, 2026", "time": "2:00 PM", "doctor": "Dr. Rohan Mehta", "specialty": "Cardiology", "status": "Confirmed"},
    ],
    "medications": [
        {"name": "Metformin", "dose": "500 mg", "schedule": "Morning, after breakfast", "taken": True},
        {"name": "Atorvastatin", "dose": "10 mg", "schedule": "Night, after dinner", "taken": False},
    ],
    "reports": [
        {"name": "Complete Blood Count", "date": "Nov 28, 2026", "category": "Blood Test"},
        {"name": "ECG Report", "date": "Nov 20, 2026", "category": "Cardiology"},
    ],
    "chat": [
        {"role": "assistant", "content": "Hello! I can help with general wellness, medication reminders, and preparing questions for your doctor."}
    ],
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


st.markdown(
    """
<style>
:root {
    --teal: #087F8C;
    --teal-dark: #075F66;
    --mint: #E7F5F4;
    --navy: #17324D;
}
.stApp { background: #F4F7F9; }
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E5EDF0;
}
.brand {
    color: var(--navy);
    font-size: 25px;
    font-weight: 800;
    padding: 8px 0 18px;
}
.brand span { color: var(--teal); }
.hero {
    background: linear-gradient(120deg, #087F8C 0%, #23A6A0 100%);
    color: white;
    border-radius: 18px;
    padding: 24px 28px;
    margin-bottom: 18px;
}
.hero h2, .hero p { color: white; margin: 0; }
.hero p { opacity: .92; margin-top: 6px; }
.metric-card, .content-card {
    background: white;
    border: 1px solid #E8EEF1;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 4px 16px rgba(23, 50, 77, 0.04);
}
.metric-card .label { color: #72838F; font-size: 13px; }
.metric-card .value { color: var(--navy); font-size: 27px; font-weight: 800; }
.metric-card .note { color: #4F7D70; font-size: 12px; }
.emergency-card {
    background: #FFF3F2;
    border: 1px solid #FFD4D0;
    border-radius: 14px;
    padding: 16px;
}
.stButton > button {
    border-radius: 9px;
    border: 1px solid #D5E1E5;
    min-height: 42px;
}
div[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    color: var(--navy);
    border: none;
    text-align: left;
    justify-content: flex-start;
}
button[kind="primary"], .stFormSubmitButton > button {
    background: var(--teal) !important;
    color: white !important;
    border: none !important;
}
.login-shell {
    max-width: 1120px;
    margin: 20px auto;
}
.login-visual {
    background: linear-gradient(145deg, #087F8C, #56B7B0);
    min-height: 560px;
    border-radius: 22px;
    padding: 42px;
    color: white;
}
.login-visual h1, .login-visual p { color: white; }
.login-panel {
    background: white;
    border-radius: 22px;
    padding: 42px;
    min-height: 560px;
}
</style>
""",
    unsafe_allow_html=True,
)


def login_page():
    left, right = st.columns([1.12, 0.88], gap="large")

    with left:
        st.markdown(
            """
            <div class="login-visual">
                <div style="font-size:28px;font-weight:800;">Care<span style="color:#D9FFF9">Bridge</span></div>
                <div style="margin-top:130px;">
                    <h1 style="font-size:42px;">Healthcare that<br>moves with you.</h1>
                    <p style="font-size:17px;line-height:1.6;">Manage appointments, medication, reports, and personal health insights in one secure place.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        st.markdown('<div class="login-panel">', unsafe_allow_html=True)
        st.markdown("### Welcome back")
        st.write("Sign in to your patient portal")

        email = st.text_input("Email address", placeholder="patient@example.com")
        password = st.text_input("Password", type="password", placeholder="Enter your password")

        col1, col2 = st.columns([1, 1])
        with col1:
            remember = st.checkbox("Remember me")
        with col2:
            st.markdown('<p style="text-align:right;margin-top:8px;"><a href="#" style="color:#087F8C;">Forgot password?</a></p>', unsafe_allow_html=True)

        if st.button("Sign in", type="primary", use_container_width=True):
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
                        st.error("Invalid email or password.")
                except requests.RequestException:
                    st.error("Backend unavailable. Use the demo portal below.")

        if st.button("Explore demo portal", use_container_width=True):
            st.session_state.token = "demo-token"
            st.session_state.patient = {
                "name": "Aakanksha Mourya",
                "email": "aakanksha@example.com",
                "age": 28,
                "blood_group": "O+",
                "phone": "+91 98765 43210",
            }
            st.rerun()

        with st.expander("Create a patient account"):
            with st.form("registration"):
                full_name = st.text_input("Full name")
                new_email = st.text_input("Email")
                new_password = st.text_input("Create password", type="password")
                consent = st.checkbox("I consent to processing my health information.")
                submitted = st.form_submit_button("Create account", type="primary")
                if submitted:
                    if len(new_password) < 8:
                        st.error("Password must be at least 8 characters.")
                    elif not full_name or not new_email or not consent:
                        st.error("Complete all fields and provide consent.")
                    else:
                        st.success("Account details are ready. Connect /register endpoint to save them.")
        st.markdown("</div>", unsafe_allow_html=True)


def overview_page(patient):
    first_name = patient.get("name", "Patient").split()[0]
    st.markdown(
        f"""
        <div class="hero">
            <h2>Good morning, {first_name}</h2>
            <p>Here is a summary of your health and upcoming care.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)
    cards = [
        ("Heart rate", "72 bpm", "Normal range", "❤️"),
        ("Blood pressure", "118/76", "mmHg • Normal", "🩺"),
        ("Blood glucose", "92 mg/dL", "Fasting • Normal", "🩸"),
        ("Next appointment", "Dec 09", "10:30 AM", "📅"),
    ]
    for column, (label, value, note, icon) in zip((col1, col2, col3, col4), cards):
        with column:
            st.markdown(
                f'<div class="metric-card"><div class="label">{icon} {label}</div>'
                f'<div class="value">{value}</div><div class="note">{note}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    left, right = st.columns([1.55, 1])
    with left:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("### Health trend")
        st.caption("Last 7 readings")
        chart_data = {
            "Blood pressure": [116, 119, 117, 121, 118, 120, 118],
            "Heart rate": [68, 71, 70, 74, 69, 73, 72],
        }
        st.line_chart(chart_data, height=250)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("### Care plan")
        st.progress(75, text="Weekly plan — 75% complete")
        st.checkbox("Walk 30 minutes", value=True)
        st.checkbox("Take morning medication", value=True)
        st.checkbox("Record evening glucose", value=False)
        st.checkbox("Drink 8 glasses of water", value=False)
        st.markdown("</div>", unsafe_allow_html=True)


def appointments_page():
    st.markdown("## Appointments")
    st.caption("Schedule, review, and manage your care visits.")

    with st.expander("➕ Book a new appointment", expanded=False):
        with st.form("appointment_form"):
            specialty = st.selectbox("Specialty", ["General Physician", "Cardiology", "Dermatology", "Orthopedics", "Pediatrics"])
            doctor = st.text_input("Preferred doctor", placeholder="Optional")
            date = st.date_input("Date", value=dt.date.today() + dt.timedelta(days=1), min_value=dt.date.today())
            time = st.time_input("Time", value=dt.time(10, 30))
            reason = st.text_area("Reason for visit")
            if st.form_submit_button("Request appointment", type="primary"):
                if not reason.strip():
                    st.warning("Please describe the reason for your visit.")
                else:
                    st.session_state.appointments.append({
                        "date": date.strftime("%b %d, %Y"),
                        "time": time.strftime("%I:%M %p"),
                        "doctor": doctor or "Care team",
                        "specialty": specialty,
                        "status": "Requested",
                    })
                    st.success("Appointment request added.")

    for index, appointment in enumerate(st.session_state.appointments):
        c1, c2, c3 = st.columns([0.25, 1.4, 0.5])
        with c1:
            st.markdown(f"### {appointment['date'].split()[1].replace(',', '')}")
            st.caption(appointment["date"].rsplit(" ", 1)[0])
        with c2:
            st.markdown(f"**{appointment['doctor']}**")
            st.write(f"{appointment['specialty']} • {appointment['time']}")
        with c3:
            st.success(appointment["status"])
            if st.button("Cancel", key=f"cancel_appointment_{index}"):
                st.session_state.appointments.pop(index)
                st.rerun()
        st.divider()


def medications_page():
    st.markdown("## Medications")
    st.caption("Track adherence and keep an accurate medication list.")

    left, right = st.columns([1.4, 1])
    with left:
        for index, medicine in enumerate(st.session_state.medications):
            with st.container(border=True):
                c1, c2 = st.columns([1, 0.35])
                with c1:
                    st.markdown(f"**{medicine['name']}** — {medicine['dose']}")
                    st.caption(medicine["schedule"])
                with c2:
                    taken = st.toggle("Taken", value=medicine["taken"], key=f"medicine_{index}")
                    st.session_state.medications[index]["taken"] = taken

        with st.expander("Add medication"):
            with st.form("medication_form"):
                name = st.text_input("Medicine name")
                dose = st.text_input("Dose", placeholder="e.g. 500 mg")
                schedule = st.text_input("Schedule", placeholder="Morning, after breakfast")
                if st.form_submit_button("Add medication", type="primary"):
                    if name and dose:
                        st.session_state.medications.append({"name": name, "dose": dose, "schedule": schedule or "As directed", "taken": False})
                        st.success("Medication added.")

    with right:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("### Today’s adherence")
        taken = sum(1 for medicine in st.session_state.medications if medicine["taken"])
        total = len(st.session_state.medications)
        percent = int((taken / total) * 100) if total else 0
        st.metric("Completed", f"{taken}/{total}")
        st.progress(percent / 100)
        st.markdown("</div>", unsafe_allow_html=True)


def reports_page():
    st.markdown("## Medical reports")
    st.caption("Keep test results and visit documents organized.")

    uploaded = st.file_uploader("Upload a report", type=["pdf", "jpg", "jpeg", "png"], accept_multiple_files=True)
    if uploaded:
        for file in uploaded:
            if file.name not in [report["name"] for report in st.session_state.reports]:
                st.session_state.reports.insert(0, {
                    "name": file.name,
                    "date": dt.date.today().strftime("%b %d, %Y"),
                    "category": "Uploaded document",
                })
        st.success(f"{len(uploaded)} document(s) added to this session.")

    category = st.selectbox("Filter by category", ["All"] + sorted(set(report["category"] for report in st.session_state.reports)))
    visible_reports = st.session_state.reports if category == "All" else [report for report in st.session_state.reports if report["category"] == category]

    if not visible_reports:
        st.info("No reports match this filter.")
    for report in visible_reports:
        c1, c2, c3 = st.columns([1.5, 0.7, 0.3])
        with c1:
            st.markdown(f"**{report['name']}**")
        with c2:
            st.write(report["date"])
        with c3:
            st.caption(report["category"])


def assistant_page():
    st.markdown("## Care Assistant")
    st.caption("General health guidance only — not a replacement for professional medical advice.")

    for message in st.session_state.chat:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask a health or portal question")
    if prompt:
        st.session_state.chat.append({"role": "user", "content": prompt})
        text = prompt.lower()
        if any(word in text for word in ("blood pressure", "bp")):
            answer = "For a reading consistently above 180/120 mmHg, seek urgent medical care. For elevated or unusual readings, monitor again after resting and discuss a pattern with your clinician."
        elif "medication" in text or "medicine" in text:
            answer = "Never stop or change a prescribed medicine without contacting your clinician or pharmacist. Use the Medications section to track today’s doses."
        elif any(word in text for word in ("appointment", "book", "doctor")):
            answer = "Open Appointments to request a visit by specialty, date, time, and reason. For urgent symptoms, contact emergency services rather than waiting for an appointment."
        elif "report" in text:
            answer = "You can upload PDF or image reports in the Reports section. Keep original documents and ask your clinician to explain abnormal values."
        elif any(word in text for word in ("emergency", "chest pain", "breathing")):
            answer = "If you have chest pain, severe shortness of breath, stroke symptoms, or another life-threatening concern, call emergency services immediately."
        else:
            answer = "I can help organize appointments, medication routines, reports, and general wellness questions. Please share a concise health concern or describe the portal feature you need."
        st.session_state.chat.append({"role": "assistant", "content": answer})
        st.rerun()


def profile_page(patient):
    st.markdown("## Patient profile")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("### Identity")
        st.markdown(f"**{patient.get('name', 'Patient')}**")
        st.write(patient.get("email", ""))
        st.write(f"Blood group: {patient.get('blood_group', 'Not set')}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        with st.form("profile_form"):
            name = st.text_input("Full name", value=patient.get("name", ""))
            phone = st.text_input("Phone", value=patient.get("phone", ""))
            emergency = st.text_input("Emergency contact")
            allergies = st.text_area("Known allergies", placeholder="None known")
            conditions = st.text_area("Existing conditions", placeholder="Optional")
            if st.form_submit_button("Save profile", type="primary"):
                patient["name"] = name
                patient["phone"] = phone
                st.session_state.patient = patient
                st.success("Profile updated for this session.")


def dashboard():
    patient = st.session_state.patient or {"name": "Patient", "email": ""}

    with st.sidebar:
        st.markdown('<div class="brand">Care<span>Bridge</span></div>', unsafe_allow_html=True)
        st.markdown(f"**{patient.get('name', 'Patient')}**")
        st.caption(patient.get("email", ""))
        st.divider()

        section = st.radio(
            "Navigation",
            ["Overview", "Appointments", "Medications", "Medical Reports", "Care Assistant", "Profile"],
            label_visibility="collapsed",
        )
        st.divider()

        st.markdown(
            '<div class="emergency-card"><strong>Need urgent help?</strong><br>'
            '<span style="color:#A13A32;">Call emergency services now.</span></div>',
            unsafe_allow_html=True,
        )
        st.write("")
        if st.button("Sign out"):
            st.session_state.token = None
            st.session_state.patient = None
            st.rerun()

    if section == "Overview":
        overview_page(patient)
    elif section == "Appointments":
        appointments_page()
    elif section == "Medications":
        medications_page()
    elif section == "Medical Reports":
        reports_page()
    elif section == "Care Assistant":
        assistant_page()
    else:
        profile_page(patient)


if st.session_state.token:
    dashboard()
else:
    login_page()
