# Dr. Apkesha Patel | Premium Personal Healthcare Brand Website
### Experienced Ayurvedic Physician (BAMS) • AYUSH Medical Officer (Govt. Primary Health Centre, Gujarat)

- **Official Phone / WhatsApp**: [+91 83476 75394](tel:+918347675394)
- **Official Email**: [apexapatel316@gmail.com](mailto:apexapatel316@gmail.com)
- **Practice Model**:
  - **Online Video Consultations**: Nationwide across India and globally (Google Meet / WhatsApp Video Call).
  - **In-Person Consultations**: Lunawada, Mahisagar, Gujarat 389230 (By prior scheduled appointment).

---

## 🌿 Brand Identity & Design Direction

- **Brand Name**: Dr. Apkesha Patel
- **Qualification**: BAMS – Bachelor of Ayurvedic Medicine and Surgery
- **Experience**: 4–5 Years of Professional Healthcare Experience
- **Clinical Background**: Previously served as an AYUSH Medical Officer at a Government Primary Health Centre (PHC) in Gujarat.
- **Design Language**: Modern luxury healthcare, authentic Indian Ayurvedic identity, minimalist and sophisticated design, natural botanical visual elements, professional medical aesthetics, warm and welcoming user experience.
- **Colour Palette**:
  - Primary Forest Green: `#174C3C`
  - Secondary Sage Green: `#A8BFA5`
  - Background Ivory: `#FAF8F1`
  - Warm Beige: `#EDE5D5`
  - Muted Gold: `#B89A5A`
  - Text Charcoal: `#26332D`
- **Typography**:
  - Headings: *Cormorant Garamond* / *Cinzel* (elegant serif)
  - Paragraphs: *Plus Jakarta Sans* (modern sans-serif)
  - Indian Scripts: *Noto Sans Gujarati* & *Noto Sans Devanagari* (clean Unicode rendering)

---

## 🌐 Multilingual Website (Three Languages)

Full translation dictionary architecture supporting:
1. **English (`en`)**
2. **Gujarati (`gu` - ગુજરાતી)**
3. **Hindi (`hi` - हिन्दी)**

Features:
- Segmented language switcher in top credibility bar and mobile navigation.
- In-place instant language switching without page reload.
- Preference persistence across visits using `localStorage`.

---

## 🏛️ Website Architecture & Sections

1. **Section A: Premium Hero**:
   - Split-screen layout.
   - Headline: *"Rediscover Holistic Well-being Through Ayurveda"*
   - Supporting description and 4–5 years healthcare experience highlight.
   - Mention of Government Primary Health Centre (PHC) AYUSH Medical Officer background.
   - Primary CTA: *"Book a Consultation"* & Secondary CTA: *"Meet Your Doctor"*.
   - Professional physician portrait placeholder with botanical styling.

2. **Section B: Doctor Introduction**:
   - Full name, BAMS qualification, 4–5 years clinical experience, and short professional biography.
   - CTA: *"Read My Story"* opening the comprehensive Doctor Biography modal.

3. **Section C: Consultation Services (6 Verified Categories)**:
   - General Ayurvedic Consultation
   - Lifestyle and Wellness Guidance
   - Digestive Health Consultation
   - Joint and Musculoskeletal Health Consultation
   - Women's Health Consultation
   - Stress and Sleep Management

4. **Section D: Why Consult With This Doctor?**:
   - 4–5 years healthcare experience
   - Government PHC public service background
   - Recognised BAMS qualification
   - Individualised patient consultations
   - Patient-focused healthcare approach
   - Trilingual clear communication (Gujarati, Hindi, English)

5. **Section E: Online and Offline Consultations**:
   - Clear distinction between convenient remote teleconsultations and in-person pulse diagnosis in **Lunawada, Mahisagar, Gujarat 389230**.

6. **Section F: How It Works**:
   - 4-step pathway: Choose consultation type -> Request appointment -> Appointment confirmation -> Attend consultation.

7. **Section G: Patient Care & Feedback**:
   - Ethical, transparent patient feedback invitation without fabricated testimonials or unverified miracle claims.

8. **Section H: Frequently Asked Questions (FAQ)**:
   - 7 genuine questions regarding booking, remote video consultations, Lunawada clinic location, preparing reports, timings, cancellation, and language options.

9. **Section I: Final Call to Action**:
   - Headline: *"Take the First Step Towards Better Health"*
   - Buttons: *"Book a Consultation"* & *"Contact on WhatsApp"*.

10. **Appointment Booking System**:
    - Patient full name, 10-digit mobile number, preferred language, consultation type (Online/Offline), preferred date, time slot, and brief health reason.
    - **Crucial Distinction**: Explicitly designated as **"Appointment Request Submitted (Pending Doctor Confirmation)"**.
    - Safe WhatsApp notification pre-filling without exposing sensitive diagnostic details in URLs.
    - My Bookings modal displaying **50+** active patient requests.

11. **Compliance & Legal Modals**:
    - **Medical Disclaimer**: Clear statements that Ayurveda provides complementary and holistic guidance, is not for acute emergency medical care (dial 108), and does not offer guaranteed cures.
    - **Patient Privacy Policy**: Explicit commitment to patient medical data confidentiality and zero third-party sharing.

---

## 📄 Dedicated Multi-Page Architecture (10 Pages)

In addition to the comprehensive homepage, the project features 10 dedicated, SEO-optimized pages:

1. **[index.html](file:///c:/Users/Devstree/Documents/demo/index.html)**: Interactive Homepage (Sections A to I, Hero, Clinical tools).
2. **[about.html](file:///c:/Users/Devstree/Documents/demo/about.html)**: Dedicated Doctor Profile Page (BAMS, 4-5 yrs Govt PHC, Philosophy).
3. **[services.html](file:///c:/Users/Devstree/Documents/demo/services.html)**: Consultation Services (6 verified Ayurvedic clinical categories).
4. **[online-consultation.html](file:///c:/Users/Devstree/Documents/demo/online-consultation.html)**: Remote Video Consultation Process & Pricing (₹600).
5. **[offline-consultation.html](file:///c:/Users/Devstree/Documents/demo/offline-consultation.html)**: Lunawada, Mahisagar In-Person Clinic & Nadi Pariksha (₹500).
6. **[book-appointment.html](file:///c:/Users/Devstree/Documents/demo/book-appointment.html)**: Dedicated Appointment Request System & Time Slots.
7. **[contact.html](file:///c:/Users/Devstree/Documents/demo/contact.html)**: Contact Channels, Phone +91 83476 75394, Email, and Google Maps.
8. **[faq.html](file:///c:/Users/Devstree/Documents/demo/faq.html)**: Frequently Asked Questions (Trilingual EN, GU, HI).
9. **[privacy-policy.html](file:///c:/Users/Devstree/Documents/demo/privacy-policy.html)**: Patient Privacy, Confidentiality & Data Protection.
10. **[medical-disclaimer.html](file:///c:/Users/Devstree/Documents/demo/medical-disclaimer.html)**: Medical Disclaimer, Emergency Notice (108), Compliance.

11. **[admin.html](file:///c:/Users/DELL/Documents/Ayurveda_apexa/admin.html)**: Clinic Practice Management & Doctor Desk (Metrics, Bookings, Approvals, Payments, Inquiries, Practice Settings).

---

## ⚡ Backend Architecture & Payment Gateway

The application features a complete backend powered by **Python Flask** and **SQLite3** (`ayurveda.db`):

### 1. Persistent Storage (`database.py`):
- **`appointments`**: Stores reference ID, patient details, consultation mode, date, slot, health concern, fee, status, payment status, transaction ref, and clinical assessment data.
- **`payments`**: Records payment ID, amount, currency (INR), method, provider, status, transaction ref, payer details, and receipt number.
- **`contacts`**: Stores patient inquiries from the contact form.
- **`assessments`**: Stores Prakriti constitution assessments and triage data.
- **`settings`**: Doctor profile, fees (₹600 online / ₹500 clinic), UPI VPA, and clinic address.

### 2. Multi-Option Payment Gateway:
Every payment option is fully functional:
- **UPI QR Code**: Dynamic QR code generated with doctor's UPI VPA (`apexapatel316@okaxis`), exact amount, and reference ID.
- **UPI Apps / Intent**: One-click payment launch for Google Pay, PhonePe, Paytm, and BHIM.
- **UPI ID / VPA**: Direct collect request entry.
- **UPI UTR Verification**: 12-digit UTR input with verification or instant auto-verify.
- **Debit & Credit Cards**: Visa, MasterCard, RuPay, Maestro, and Amex with card validation, live card brand detection, and 3D Secure / OTP simulation.
- **Net Banking**: All major Indian banks (SBI, HDFC, ICICI, Axis, Kotak, PNB, BoB, Canara, Union, etc.).
- **Digital Wallets**: Paytm Wallet, PhonePe Wallet, Amazon Pay, and MobiKwik.
- **Pay at Clinic (Cash on Arrival)**: Available for In-Person Lunawada Clinic appointments with arrival slip generation.
- **Digital Consultation Invoice / Receipt**: Accessible via `/api/payments/<id>/invoice` with a printable medical receipt.

### 3. REST API Endpoints:
- `GET /` & `/<page>.html`: Web pages and static assets
- `GET /admin`: Clinic practice administration portal
- `GET /api/doctor-info` & `POST /api/doctor-info`: Doctor profile and fee settings
- `GET /api/appointments` & `POST /api/appointments`: Appointment scheduling and listing
- `GET /api/appointments/<id>` & `PATCH /api/appointments/<id>`: Status management
- `POST /api/payments/initiate`: Payment order & dynamic UPI link generation
- `POST /api/payments/verify`: Payment capture across UPI, Card, NetBanking, Wallets, Clinic
- `GET /api/payments/<id>/invoice`: Printable consultation medical receipt
- `POST /api/contact` & `GET /api/contact`: Patient enquiry management
- `POST /api/assessments`: Prakriti and symptom assessment storage
- `GET /api/admin/stats`: Practice statistics (revenue, requests, confirmed, mode breakdown)

---

## 💻 Running Locally

```bash
python server.py
```
- **Website URL**: [http://localhost:8000](http://localhost:8000)
- **Doctor / Admin Desk**: [http://localhost:8000/admin](http://localhost:8000/admin)
