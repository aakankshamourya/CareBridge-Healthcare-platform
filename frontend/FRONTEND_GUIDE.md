# CareBridge Frontend Guide

## What this is

CareBridge is a Streamlit patient-facing frontend preview inspired by the
convenience of modern digital-health platforms. It uses its own CareBridge
brand and layout. The application lives in `app.py`; no backend code is
included or changed.

The interface supports an optional `POST http://127.0.0.1:8000/login` request.
All other workflows currently use temporary Streamlit session state. The
profiles, clinician directory, prices, and any sample content are illustrative,
not real medical or provider data.

## Run locally

From the project root, run:

```powershell
python -m streamlit run frontend/app.py
```

The configured backend sign-in URL is at the top of `app.py` in `API_URL`.
Without a reachable login service, select **Explore the demo**. Demo changes
are temporary and may be cleared when the session restarts.

## Screens and features

### Sign-in and registration

- Email and password sign-in calls the existing `/login` endpoint.
- Backend errors are shown to the user; a failed connection does not pretend
  that sign-in succeeded.
- Demo access opens the patient portal with sample profile data.
- The registration form checks required fields, consent, and a minimum
  password length. It does not create an account until a backend registration
  endpoint is connected.

### Home

- Welcome panel and city selector.
- Search field for finding a care service.
- Quick links to doctors, online consultations, diagnostics and health
  essentials.
- Featured fictional clinicians and common sample tests.
- Emergency-care notice.

### Find doctors

- Search by clinician name or specialty.
- Filter by specialty and sort by recommendation order, rating or consultation
  fee.
- View sample clinician experience, ratings, consultation modes and fees.
- Submit an appointment request. The request appears under **My appointments**.

### Online consultation

- Choose a specialty, preferred clinician, date and time window.
- Provide a short reason and acknowledge the emergency-care notice.
- Create a demo request visible under **My appointments**.
- Video calls, provider availability and real clinical triage are not
  implemented in the frontend.

### Lab tests

- Search the sample test catalogue and filter by category.
- Add tests to the cart; repeated additions increase quantity.
- The catalogue, test details and prices are examples. No collection is booked.

### Pharmacy / health essentials

- Browse sample home-care devices and everyday essentials by category.
- Add items to the shared cart.
- This preview does not sell or recommend prescription medicines.

### My appointments

- Review consultation and doctor-visit requests.
- See visit mode, requested date, time and status.
- Remove a request from the local preview. This does not cancel a real clinical
  appointment.

### Health records

- Select PDF or image documents and list them in the current session.
- Remove a listed document.
- Files are not uploaded to a backend or persisted. Do not use real sensitive
  records in demo mode.

### My health

- View counts for appointments, records and cart items.
- Enter personal wellness readings with a timestamp and view the recent list.
- Check off lightweight wellness reminders.
- The app does not interpret readings, diagnose conditions, or monitor a
  clinician-approved care plan.

### Cart and orders

- Review lab tests and essentials, adjust quantities and remove items.
- Enter a delivery/collection address and choose a payment preference.
- Create a clearly labelled demo order request.
- No payment is processed and no real order is placed.

### Help and support

- Read answers about appointments, records, demo data and emergencies.
- Validate a contact form. A backend support endpoint is needed to submit it.

## Frontend state and integration boundary

The UI state is held in `st.session_state` in `app.py`. It is not a database and
should not be treated as durable storage. The only network request currently
implemented is sign-in. Before production, connect backend APIs and replace
session-only actions for:

| UI workflow | Suggested backend operation |
| --- | --- |
| Sign-in | `POST /login` returning an access token and patient profile |
| Registration | `POST /register` with validated consent and password handling |
| Doctor search | `GET /doctors?specialty=&q=&sort=` |
| Appointment request/cancel | `POST /appointments`, `DELETE /appointments/{id}` |
| Consultation request | `POST /consultations` |
| Test catalogue and booking | `GET /lab-tests`, `POST /lab-orders` |
| Essentials catalogue and orders | `GET /products`, `POST /orders` |
| Health records | Secure upload/list/delete endpoints with authorization |
| Patient profile and wellness readings | `GET/PATCH /patients/me`, `POST /vitals` |
| Support form | `POST /support-requests` |
| Payments | Server-created checkout/payment intent and verified callback |

These are integration suggestions, not implemented backend routes. Adapt their
names and schemas to the backend you build. Send authorization tokens securely,
validate inputs on both sides, handle loading/error/empty states, and never
trust prices or patient identifiers supplied by the browser.

## Privacy and clinical safety

- The demo intentionally labels fictional data, local-only actions and
  non-functional service integrations.
- Never deploy real patient information using this session-only storage.
- A production deployment needs suitable privacy/security review, consent,
  authentication and authorization, audit controls, secure storage, retention
  rules, and jurisdiction-appropriate compliance.
- The assistant and wellness UI do not provide diagnosis or emergency care.
  Emergency notices direct patients to local emergency services.
- Display clinical information from verified backend sources; do not treat
  sample values or thresholds in a prototype as medical guidance.

## File scope

- `app.py`: Streamlit UI, demo state, login integration and page workflows.
- `FRONTEND_GUIDE.md`: this feature and integration reference.
- `FRONTEND_GUIDE.pdf`: printable companion guide.

All project deliverables for this request are kept directly inside `frontend`.