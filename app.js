// ============================================================
// DR. APKESHA PATEL - AYURVEDIC HEALTHCARE PLATFORM ENGINE
// BAMS | 4+ Years Experience | AYUSH Medical Officer (Govt. PHC, Gujarat)
// Practice: Online Consultations & Lunawada Clinic (Mahisagar, Gujarat 389230)
// ============================================================

const DEFAULT_DOCTOR_DATA = {
  name: "Dr. Apkesha Patel",
  degree: "BAMS – Bachelor of Ayurvedic Medicine and Surgery",
  title: "Ayurvedic Physician | AYUSH Medical Officer (Govt. Primary Health Centre, Gujarat)",
  experience: "4+ Years of Professional Healthcare Experience",
  background: "Previously served as an AYUSH Medical Officer at a Government Primary Health Centre (PHC) in Gujarat",
  regNo: "Gujarat Ayurvedic Board Registered",
  clinicName: "Dr. Apkesha Patel Ayurvedic Consultation Clinic",
  address: "Lunawada, Mahisagar, Gujarat 389230",
  city: "Lunawada, Mahisagar, Gujarat - 389230",
  phone: "+91 83476 75394",
  whatsapp: "918347675394",
  email: "apexapatel316@gmail.com",
  inClinicFee: 500,
  onlineFee: 600,
  bookingWindowDays: 14,
  razorpayConfigured: false,
  paymentPolicy: "required_all",
  opdTimings: "Mon – Sat: 5:00 PM – 8:30 PM & Sun: 9:30 AM – 1:00 PM (By Prior Appointment)",
  teleTimings: "Daily: 2:00 PM – 4:30 PM & 8:30 PM – 9:30 PM (Pan-India & Worldwide Video Call)",
  aboutBio: "Dr. Apkesha Patel is an experienced Ayurvedic physician (BAMS) with 4+ years of dedicated professional healthcare experience, including foundational clinical service as an AYUSH Medical Officer at a Government Primary Health Centre (PHC) in Gujarat. Her practice combines authentic classical Ayurvedic principles (Hetu Viparita Chikitsa, Prakriti evaluation, and Pathya-Apathya nutritional guidance) with modern clinical acumen to provide root-cause relief for chronic disorders. Fluent in Gujarati, Hindi, and English, she offers both convenient online consultations for patients worldwide and in-person consultations in Lunawada, Mahisagar, Gujarat."
};

// ============================================================
// MULTILINGUAL TRANSLATION DICTIONARY (EN, GU, HI)
// ============================================================
const I18N = {
  en: {
    langName: "English",
    topNotice: "AYUSH Medical Officer • Govt. Primary Health Centre (PHC), Gujarat • 4+ Years Healthcare Experience",
    navHome: "Home",
    navAbout: "About Doctor",
    navServices: "Services",
    navOnline: "Online Consultation",
    navOffline: "Clinic Visit",
    navReviews: "Testimonials",
    navFaq: "FAQ",
    navContact: "Contact",
    btnBookNow: "Schedule Appointment",
    btnCardBook: "Book Now",
    btnWhatsApp: "WhatsApp",
    myBookingsLabel: "My Bookings",

    // Hero
    heroBadge: "Personalised Ayurvedic Healthcare",
    heroHeading: "Your Journey to Better Health Begins with a Doctor Who Listens.",
    heroDesc: "Experience personalised Ayurvedic healthcare guidance with Dr. Apkesha Patel, combining traditional Ayurvedic principles with a compassionate, patient-focused approach.",
    heroGovtTag: "BAMS Physician • 4+ Years Healthcare Experience • AYUSH Medical Officer (Govt. PHC, Gujarat) • Online Consultations Across India & Lunawada Clinic.",
    heroBtnBook: "Schedule Appointment",
    heroBtnMeet: "Meet Dr. Apkesha",
    heroStat1Val: "4+ Yrs",
    heroStat1Lbl: "Clinical Experience",
    heroStat2Val: "Govt. PHC",
    heroStat2Lbl: "AYUSH Medical Officer",
    heroStat3Val: "BAMS",
    heroStat3Lbl: "Ayurvedic Physician",
    heroStat4Val: "Hybrid OPD",
    heroStat4Lbl: "Lunawada",

    // Clinical Quick-Info Bar (Medicare-inspired single-physician utility strip)
    qiHoursTitle: "OPD & Video Hours",
    qiHoursLine1: "Mon – Sat: 5:00 PM – 8:30 PM",
    qiHoursLine2: "Sunday: 9:30 AM – 1:00 PM",
    qiHoursNote: "Daily online video consultation slots available.",
    qiHoursLink: "Clinic Timings & Directions",
    qiFeesTitle: "Consultation Fees",
    qiOnlineLbl: "Online Video Call",
    qiClinicLbl: "Lunawada Clinic Visit",
    qiLangsNote: "Consult in Gujarati, Hindi & English",
    qiFeesLink: "How Online Consult Works",
    qiDeskTitle: "Direct Clinic Desk",
    qiDeskSub: "Call or message for appointment queries. For medical emergencies, dial 108.",
    qiDeskLink: "Schedule Appointment",
    prakritiBadge: "Interactive Self-Assessment",
    prakritiHeading: "Understand Your Prakriti (Ayurvedic Constitution)",
    prakritiSub: "Answer 4 quick clinical questions to identify your dominant Dosha tendency before booking.",

    // Doctor Intro
    introBadge: "Doctor Profile & Credentials",
    introHeading: "Grounded in Classical Ayurveda. Dedicated to Listening.",
    introDegree: "BAMS – Bachelor of Ayurvedic Medicine and Surgery",
    introBio1: "Dr. Apkesha Patel is an experienced Ayurvedic physician dedicated to patient-centered, root-cause healing. Having served as an AYUSH Medical Officer at a Government Primary Health Centre in Gujarat, she brings 4+ years of grounded frontline healthcare experience.",
    introBio2: "Her clinical philosophy focuses on treating the individual, not merely the symptom. She designs personalised guidance integrating classical Shastriya principles, Dinacharya (daily rhythm), and Pathya-Apathya (tailored nutrition).",
    introBtnStory: "Know Your Doctor",

    // Services
    servicesBadge: "Consultation Services",
    servicesHeading: "Personalised Ayurvedic Consultations",
    servicesSub: "Ethical, individualised healthcare guidance tailored to your unique Prakriti (constitution) and health history.",

    // Why Choose
    whyBadge: "Trusted Ayurvedic Care",
    whyHeading: "Why Patients Choose Ayurveda Apeksha",
    whySub: "Unhurried clinical listening, classical Ayurvedic diagnosis, and transparent care across Gujarati, Hindi, and English.",
    why1Title: "4+ Years Clinical Experience",
    why1Desc: "Hands-on clinical experience supporting acute and chronic healthcare needs across public health and private clinic settings.",
    why2Title: "Government PHC Background",
    why2Desc: "Public health service as an AYUSH Medical Officer in Gujarat, cultivating sharp diagnostic judgement.",
    why3Title: "Recognised BAMS Degree",
    why3Desc: "Formal Bachelor of Ayurvedic Medicine & Surgery training in classical pharmacology and Nadi Pariksha.",
    why4Title: "Personalised Care Protocols",
    why4Desc: "No generic pre-packaged kits. Every patient receives a tailored diet, lifestyle, and herbal plan.",
    why5Title: "Patient-Focused Listening",
    why5Desc: "Unhurried consultations with clear explanations of root causes and practical recovery steps.",
    why6Title: "Gujarati, Hindi & English",
    why6Desc: "Consult fluently in your preferred language so you and your family feel completely understood.",
    why7Title: "Transparent Consultation Fees",
    why7Desc: "Clear pricing (₹600 Online • ₹500 In-Person Clinic) with zero hidden charges or compulsory kits.",
    why8Title: "Secure Booking & Confidentiality",
    why8Desc: "Protected Razorpay checkout, official PDF receipts, and strictly confidential patient health records.",

    // Consultation Modes
    modesBadge: "Consultation Options",
    modesHeading: "Online & In-Person Consultations",
    modesSub: "Choose remote video consultation from home or visit our clinic in Lunawada, Mahisagar.",
    onlineTitle: "Online Video Consultation",
    onlineSub: "Remote consultation from anywhere in India or abroad",
    onlineStep1: "Select Online Consultation, preferred date, and available time slot",
    onlineStep2: "Complete consultation fee (₹600) securely online",
    onlineStep3: "Join 1-on-1 video consultation via Google Meet or WhatsApp",
    onlineStep4: "Receive digital prescription & personalised diet guidance",
    onlineBtn: "Book Online Consultation",
    offlineTitle: "In-Person Clinic Consultation",
    offlineSub: "Physical assessment & Nadi Pariksha in Lunawada, Gujarat",
    offlineLoc: "Lunawada, Mahisagar, Gujarat 389230",
    offlineTiming: "Mon – Sat: 5:00 PM – 8:30 PM & Sun: 9:30 AM – 1:00 PM",
    offlineNote: "Includes physical examination and classical pulse assessment (Nadi Pariksha) • ₹500",
    offlineBtn: "Book Clinic Visit",

    // How It Works
    howBadge: "Simple Booking Process",
    howHeading: "How Appointment Booking Works",
    howSub: "Four clear steps from scheduling to consultation.",
    how1Title: "1. Choose Consultation Type",
    how1Desc: "Select Online Video Call (₹600) or In-Person Clinic Visit in Lunawada (₹500).",
    how2Title: "2. Pick Date & Time Slot",
    how2Desc: "Choose an available date and open time slot matching your schedule.",
    how3Title: "3. Enter Details & Confirm",
    how3Desc: "Provide your contact details and complete secure payment or clinic booking.",
    how4Title: "4. Attend Consultation",
    how4Desc: "Receive your booking confirmation and consult Dr. Apkesha in your chosen language.",

    // Education & Academic Qualifications
    eduBadge: "Academic Credentials",
    eduHeading: "Education & Academic Qualifications",
    eduSub: "Academic excellence and professional training behind personalised Ayurvedic healthcare.",
    edu1Title: "BAMS — Bachelor of Ayurvedic Medicine & Surgery",
    edu1Role: "Primary Medical Qualification",
    edu1Inst: "Recognised Ayurvedic Medical University (Gujarat • Institution & Year Editable)",
    edu1Desc: "Comprehensive medical education covering Ashtanga Hridaya, Charaka Samhita, Dravyaguna (Ayurvedic pharmacology), Rog Nidan (clinical diagnosis), and Nadi Pariksha.",
    edu2Title: "AYUSH Medical Officer — Public Health Service",
    edu2Role: "4+ Years Clinical Experience",
    edu2Inst: "Government Primary Health Centre (PHC), Gujarat",
    edu2Desc: "Frontline clinical management of chronic digestive, musculoskeletal, respiratory, women’s health, and preventive care cases across community primary health settings.",

    // Certifications & Achievements
    certBadge: "Credentials & Records",
    certHeading: "Certifications & Professional Achievements",
    certSub: "Recognised qualifications and continuous professional development.",
    certViewBtn: "View Certificate",
    certVerifiedNote: "Verified professional credentials & official document placeholders ready for upload.",

    // Client Testimonials ("Trusted by Our Patients")
    feedbackBadge: "Patient Care & Trust",
    feedbackHeading: "Trusted by Our Patients",
    feedbackDesc: "Real experiences that reflect our commitment to personalised Ayurvedic healthcare.",
    feedbackEmptyTitle: "Share Your Consultation Experience",
    feedbackEmptyDesc: "Genuine patient feedback is published here only with explicit consent after verification by Dr. Apkesha Patel.",
    feedbackShareBtn: "Share Your Feedback",
    feedbackPillar1: "No Fabricated Star Ratings",
    feedbackPillar2: "Consent-Only Publication",
    feedbackPillar3: "Transparent Clinical Standards",
    feedbackInvite: "Consulted with Dr. Apkesha Patel? Share your genuine experience for verified publication.",
    fbModalTitle: "Share Your Patient Feedback",
    fbModalSub: "Your real experience helps other families make informed care decisions and appears live once submitted with your consent.",
    fbNameLabel: "Your Name (Private, not shown publicly) *",
    fbPhoneLabel: "Registered Mobile (Optional, kept private)",
    fbModeLabel: "Consultation Type *",
    fbFocusLabel: "Health Focus *",
    fbRatingLabel: "Consultation Experience Rating (Optional)",
    fbMessageLabel: "Your Consultation Experience *",
    fbShowNameLabel: "Show my name publicly with this review (leave unchecked to hide my name as 'Verified Patient').",
    fbConsentLabel: "I confirm this is my genuine consultation experience and give consent for Dr. Apkesha Patel to publish it on Ayurveda Apeksha after verification.",
    fbSubmitBtn: "Submit Feedback for Review",
    fbWhatsAppAlt: "Prefer WhatsApp? Send feedback directly",
    fbSuccessTitle: "Thank You for Sharing Your Feedback",
    fbSuccessMsg: "Your experience has been published live under Trusted by Our Patients.",
    fbErrName: "Please enter your name or initials.",
    fbErrMsg: "Please enter your feedback message.",
    fbErrBanned: "Your feedback contains restricted or inappropriate words and cannot be published. Please use respectful language.",
    fbErrConsent: "Please check the consent box so we know you agree to publish your feedback.",
    prakritiHomeTitle: "Unsure of your Dosha balance?",
    prakritiHomeDesc: "Take our 60-second Prakriti (Vata · Pitta · Kapha) self-check and carry the result directly into your booking.",
    prakritiHomeBtn: "60-Sec Prakriti Check",
    postConsult1Title: "Digital Prescription PDF",
    postConsult1Desc: "Clear dosage & classical formulation guidance shared after every consultation.",
    postConsult2Title: "Home-Kitchen Diet Plan",
    postConsult2Desc: "Personalised Pathya-Apathya meal and daily routine guidance suited to your Prakriti.",
    postConsult3Title: "Transparent Care (No Forced Kits)",
    postConsult3Desc: "Fee covers the doctor consultation; medicines can be sourced from trusted local/online pharmacies.",
    nextSlotPrefix: "Next Open Slot:",

    // FAQ
    faqBadge: "Frequently Asked Questions",
    faqHeading: "Clear Answers to Common Questions",
    faqSub: "Everything you need to know about appointments, fees, reports, and consultations.",

    // Booking Form (6-Step Guided Flow)
    formBadge: "Book Appointment",
    formHeading: "Schedule Your Consultation with Dr. Apkesha Patel",
    formSub: "Follow the six clear steps below to reserve your slot and complete payment securely.",
    formModeTitle: "Step 1: Consultation Type *",
    formModeOnline: "Online Video Consultation",
    formModeOnlineFee: "₹600 • Google Meet / WhatsApp Video",
    formModeOffline: "In-Person Clinic Visit (Lunawada)",
    formModeOfflineFee: "₹500 • Lunawada, Mahisagar Clinic",
    formStep2: "Step 2: Select Date & Available Slot *",
    formStepCategory: "Health Category *",
    formStep3: "Step 3: Select Available Time Slot *",
    formStep4: "Step 3: Patient Information *",
    formStepReason: "Step 4: Brief Reason for Consultation *",
    formStepReview: "Step 5: Review Booking Details",
    formStepPayment: "Step 6: Secure Payment",
    lblName: "Full Name *",
    phName: "e.g. Rameshbhai Patel",
    intakeBasicTitle: "Basic Details",
    lblAge: "Age (Years) *",
    phAge: "0–120",
    lblSex: "Sex *",
    lblAddress: "Residential Address *",
    pastHistoryTitle: "Past Medical History *",
    pastHistoryDesc: "Please share any previous medical conditions or significant health issues.",
    comorbTitle: "Existing Comorbidities *",
    comorbDesc: "Please select any ongoing health conditions that you currently have.",
    additionalMedTitle: "Additional Medical Information *",
    lblMedications: "Current Medications *",
    lblAllergies: "Known Allergies *",
    lblPhone: "Mobile Number (10 Digits) *",
    phPhone: "10-digit WhatsApp number",
    lblEmail: "Email Address (Optional)",
    phEmail: "e.g. name@example.com",
    lblLang: "Preferred Language *",
    lblReason: "Brief Reason for Consultation *",
    phReason: "Briefly share your symptoms, duration, or health goal (minimum 10 characters)...",
    btnSubmitRequest: "Proceed to Secure Payment",
    formNotice: "Patient Privacy: Your personal and clinical information is strictly confidential and never shared with third parties.",

    // Slot & Validation Messages
    slotAvailable: "Available",
    slotBooked: "Booked",
    slotOff: "Unavailable",
    slotPast: "Passed",
    noSlotsTitle: "No Available Slots on Selected Date",
    noSlotsDesc: "Please choose another date to view open consultation times.",
    errCategoryRequired: "Please select a Health Category.",
    errNameRequired: "Please enter the patient's full name (at least 2 characters).",
    errAgeInvalid: "Please enter a valid patient age between 0 and 120 years.",
    errSexRequired: "Please select the patient's sex.",
    errAddressRequired: "Please enter the complete residential address (at least 10 characters).",
    errPastHistoryRequired: "Please select at least one option in Past Medical History (or 'No Previous Medical History').",
    errPastOtherRequired: "Please specify the 'Other' condition in Past Medical History.",
    errComorbRequired: "Please select at least one option in Existing Comorbidities (or 'None').",
    errComorbOtherRequired: "Please specify the 'Other' condition in Existing Comorbidities.",
    errMedicationsRequired: "Please enter your current medications (or type 'None').",
    errAllergiesRequired: "Please select an option under Known Allergies.",
    errAllergiesDetailsRequired: "Please specify your known allergies or select 'No known allergies'.",
    errPhoneInvalid: "Please enter a valid 10-digit Indian mobile number.",
    errEmailInvalid: "Please enter a valid email address or leave it blank.",
    errDatePast: "Please select today or a future date.",
    errSlotRequired: "Please select an available time slot.",
    errReasonRequired: "Please enter a brief reason for consultation (at least 10 characters).",
    errServerBooking: "Could not save appointment. Please check your selection and try again.",
    loadingReserving: "Reserving slot...",

    // Contact & Final CTA
    ctaHeading: "Take the First Step Towards Balanced Health",
    ctaSub: "Consult Dr. Apkesha Patel (BAMS) online from anywhere or in person at Lunawada, Mahisagar.",
    ctaBtnBook: "Book Appointment",
    ctaBtnWhatsApp: "Contact on WhatsApp",
    nhBadge: "100% Classical Ayurvedic Wellness",
    nhStamp: "Ancient Wisdom · Modern Care",
    nhLeftWord: "NATURE",
    nhRightWord: "HEALS",
    nhTagline: "Ancient Ayurveda for a Healthier Tomorrow",
    nhCta: "Explore Ayurveda",
    nhSub: "Balance · Energy · Immunity",
    nhCard1Title: "Immunity & Vitality",
    nhCard1Desc: "Natural herbs and Dinacharya for daily resilience.",
    nhCard2Title: "Pure Shastriya Herbs",
    nhCard2Desc: "Root-cause guidance backed by BAMS science.",
    nhTrust1: "100% Classical Herbs",
    nhTrust2: "BAMS Doctor Guided",
    nhTrust3: "Safe Daily Care",
    woBadge: "What We Offer",
    woHeading: "Experience the Power of Ayurveda for Better Living",
    wo1Title: "Custom Formulations",
    wo1Desc: "Classical Shastriya herbs thoughtfully matched to your Prakriti and daily Agni balance.",
    wo2Title: "Personalized Consultation",
    wo2Desc: "Calm 1-on-1 BAMS evaluation online from anywhere or in person at our Lunawada clinic.",
    wo3Title: "Lifestyle Coaching",
    wo3Desc: "Sustainable Dinacharya, restorative sleep routines, and kitchen nutrition suited to your home.",
    wo4Title: "Joint & Vitality Care",
    wo4Desc: "Gentle root-cause Vata balancing, mobility care, and natural herbal oil guidance.",
    woBtnMore: "Learn more",
    woBtnBook: "Book consultation",
    svcTrust1: "Trusted Care",
    svcTrust2: "Holistic Approach",
    svcTrust3: "Expert Guidance",
    svcExploreBtn: "Explore Our Services",
    contactBadge: "Contact & Clinic Location",
    contactHeading: "Visit or Reach Our Consultation Desk",
    contactSub: "For appointment queries, clinic directions, or report sharing prior to consultation.",
    disclaimerTitle: "Medical Disclaimer & Compliance Notice",
    disclaimerClose: "Close Disclaimer",
    privacyTitle: "Patient Privacy & Confidentiality Policy",
    privacyClose: "Close Policy"
  },

  gu: {
    langName: "ગુજરાતી",
    topNotice: "આયુષ મેડિકલ ઓફિસર • સરકારી પ્રાથમિક આરોગ્ય કેન્દ્ર (PHC), ગુજરાત • ૪+ વર્ષનો અનુભવ",
    navHome: "હોમ",
    navAbout: "ડૉક્ટર પરિચય",
    navServices: "સેવાઓ",
    navOnline: "ઓનલાઇન પરામર્શ",
    navOffline: "રૂબરૂ ક્લિનિક",
    navReviews: "દર્દી પ્રતિભાવ",
    navFaq: "પ્રશ્નોત્તરી",
    navContact: "સંપર્ક",
    btnBookNow: "એપોઇન્ટમેન્ટ બુક કરો",
    btnCardBook: "બુક કરો",
    btnWhatsApp: "વોટ્સએપ",
    myBookingsLabel: "મારી એપોઇન્ટમેન્ટ",

    heroBadge: "વ્યક્તિગત આયુર્વેદિક આરોગ્ય સંભાળ",
    heroHeading: "શ્રેષ્ઠ સ્વાસ્થ્યની સફર એવા ડૉક્ટરથી શરૂ થાય છે જે તમને ધ્યાનથી સાંભળે છે.",
    heroDesc: "ડૉ. અપેક્ષા પટેલ સાથે પરંપરાગત આયુર્વેદિક સિદ્ધાંતો અને દર્દી-કેન્દ્રિત સંભાળનો સમન્વય ધરાવતું વ્યક્તિગત આયુર્વેદિક માર્ગદર્શન મેળવો.",
    heroGovtTag: "BAMS • ૪+ વર્ષનો અનુભવ • સરકારી PHC આયુષ મેડિકલ ઓફિસર અનુભવ • ભારતભરમાં ઓનલાઇન અને લુણાવાડામાં રૂબરૂ પરામર્શ.",
    heroBtnBook: "એપોઇન્ટમેન્ટ બુક કરો",
    heroBtnMeet: "ડૉ. અપેક્ષાને મળો",
    heroStat1Val: "૪+ વર્ષ",
    heroStat1Lbl: "તબીબી અનુભવ",
    heroStat2Val: "સરકારી PHC",
    heroStat2Lbl: "આયુષ મેડિકલ ઓફિસર",
    heroStat3Val: "BAMS",
    heroStat3Lbl: "આયુર્વેદિક ચિકિત્સક",
    heroStat4Val: "હાઇબ્રિડ OPD",
    heroStat4Lbl: "લુણાવાડા",

    qiHoursTitle: "OPD અને વિડીયો સમય",
    qiHoursLine1: "સોમ – શનિ: સાંજે ૫:૦૦ – ૮:૩૦",
    qiHoursLine2: "રવિવાર: સવારે ૯:૩૦ – ૧:૦૦",
    qiHoursNote: "દરરોજ ઓનલાઇન વિડીયો પરામર્શ સ્લોટ ઉપલબ્ધ.",
    qiHoursLink: "ક્લિનિક સમય અને સરનામું",
    qiFeesTitle: "પરામર્શ ફી",
    qiOnlineLbl: "ઓનલાઇન વિડીયો કોલ",
    qiClinicLbl: "લુણાવાડા ક્લિનિક મુલાકાત",
    qiLangsNote: "ગુજરાતી, હિન્દી અને અંગ્રેજીમાં પરામર્શ",
    qiFeesLink: "ઓનલાઇન પરામર્શ પ્રક્રિયા",
    qiDeskTitle: "ડાયરેક્ટ ક્લિનિક ડેસ્ક",
    qiDeskSub: "એપોઇન્ટમેન્ટ પૂછપરછ માટે કૉલ/વોટ્સએપ કરો. ઇમરજન્સીમાં 108 પર કૉલ કરો.",
    qiDeskLink: "એપોઇન્ટમેન્ટ બુક કરો",
    prakritiBadge: "આયુર્વેદિક સ્વ-મૂલ્યાંકન",
    prakritiHeading: "તમારી પ્રકૃતિ (દોષ પ્રકાર) જાણો",
    prakritiSub: "પરામર્શ પહેલાં તમારી મુખ્ય દોષ પ્રકૃતિ જાણવા ૪ સરળ પ્રશ્નોના જવાબ આપો.",

    introBadge: "ડૉક્ટર પરિચય અને લાયકાત",
    introHeading: "શાસ્ત્રીય આયુર્વેદ પર આધારિત સહાનુભૂતિપૂર્ણ અને મૂળ-કારણ સારવાર",
    introDegree: "BAMS – બેચલર ઓફ આયુર્વેદિક મેડિસિન એન્ડ સર્જરી",
    introBio1: "ડૉ. અપેક્ષા પટેલ એક સમર્પિત આયુર્વેદિક ચિકિત્સક છે, જે રોગના મૂળ કારણને સમજીને સચોટ સારવાર આપવા માટે પ્રતિબદ્ધ છે. ગુજરાતના સરકારી PHC ખાતે આયુષ મેડિકલ ઓફિસર તરીકે સેવા આપીને તેમણે વિવિધ રોગોના નિદાનનો ઊંડો અનુભવ મેળવ્યો છે.",
    introBio2: "તેમની સારવાર પદ્ધતિ માત્ર લક્ષણોને દબાવવાને બદલે દર્દીની પ્રકૃતિ, અગ્નિ, દિનચર્યા અને પથ્ય-અપથ્ય આહાર પર આધારિત હોય છે.",
    introBtnStory: "તમારા ડૉક્ટરને ઓળખો",

    servicesBadge: "પરામર્શ સેવાઓ",
    servicesHeading: "વ્યક્તિગત આયુર્વેદિક પરામર્શ",
    servicesSub: "તમારી પ્રકૃતિ અને સ્વાસ્થ્ય સ્થિતિ અનુસાર પ્રામાણિક આયુર્વેદિક માર્ગદર્શન.",

    whyBadge: "વિશ્વસનીય આયુર્વેદ સંભાળ",
    whyHeading: "દર્દીઓ આયુર્વેદ અપેક્ષાને કેમ પસંદ કરે છે",
    whySub: "પારદર્શિતા, તબીબી નીતિશાસ્ત્ર અને ગુજરાતી, હિન્દી તથા અંગ્રેજીમાં સરળ પરામર્શ.",
    why1Title: "૪+ વર્ષનો ક્લિનિકલ અનુભવ",
    why1Desc: "જાહેર આરોગ્ય કેન્દ્રો અને ક્લિનિકમાં વિવિધ રોગોના દર્દીઓની તપાસ અને સારવારનો નક્કર અનુભવ.",
    why2Title: "સરકારી PHC સેવા અનુભવ",
    why2Desc: "ગુજરાતના સરકારી પ્રાથમિક આરોગ્ય કેન્દ્રમાં આયુષ મેડિકલ ઓફિસર તરીકેની જમીની સેવા.",
    why3Title: "માન્ય BAMS પદવી",
    why3Desc: "આયુર્વેદિક મેડિસિન એન્ડ સર્જરીની ડિગ્રી સાથે નાડી પરીક્ષણ અને શાસ્ત્રીય ઔષધનું જ્ઞાન.",
    why4Title: "વ્યક્તિગત સારવાર યોજના",
    why4Desc: "કોઈ તૈયાર પેકેજ નહીં; દરેક દર્દી માટે તેમની પ્રકૃતિ મુજબ અલગ આહાર અને ઔષધ આયોજન.",
    why5Title: "દર્દી-કેન્દ્રિત સંભાળ",
    why5Desc: "પૂરતો સમય આપીને શાંતિથી સાંભળવું અને બીમારીના કારણની સરળ સમજૂતી આપવી.",
    why6Title: "ગુજરાતી, હિન્દી અને અંગ્રેજી",
    why6Desc: "તમારી અનુકૂળ ભાષામાં સરળતાથી વાતચીત, જેથી પરિવાર સહિત સૌ નિશ્ચિંત રહી શકે.",
    why7Title: "પારદર્શક પરામર્શ ફી",
    why7Desc: "સ્પષ્ટ ફી (ઓનલાઇન ₹૬૦૦ • ક્લિનિક ₹૫૦૦) — કોઈ છુપા ચાર્જ કે ફરજિયાત દવાની કિટ વગર.",
    why8Title: "સુરક્ષિત બુકિંગ અને ગોપનીયતા",
    why8Desc: "સુરક્ષિત Razorpay પેમેન્ટ, તાત્કાલિક PDF રસીદ અને સંપૂર્ણ ગોપનીય આરોગ્ય રેકોર્ડ.",

    modesBadge: "પરામર્શ વિકલ્પો",
    modesHeading: "ઓનલાઇન અને રૂબરૂ પરામર્શ",
    modesSub: "ઘરબેઠા વિડીયો કોલ દ્વારા અથવા લુણાવાડા ક્લિનિક પર રૂબરૂ મુલાકાત લો.",
    onlineTitle: "ઓનલાઇન વિડીયો પરામર્શ",
    onlineSub: "ભારત કે વિદેશમાં ગમે ત્યાંથી અનુકૂળ પરામર્શ",
    onlineStep1: "ઓનલાઇન વિકલ્પ, તારીખ અને ઉપલબ્ધ સમય સ્લોટ પસંદ કરો",
    onlineStep2: "સુરક્ષિત ઓનલાઇન પેમેન્ટ (₹૬૦૦) પૂર્ણ કરો",
    onlineStep3: "Google Meet અથવા WhatsApp વિડીયો દ્વારા ૧-ઓન-૧ ચર્ચા કરો",
    onlineStep4: "વોટ્સએપ/ઇમેઇલ પર ડિજિટલ પ્રિસ્ક્રિપ્શન અને આહાર ચાર્ટ મેળવો",
    onlineBtn: "ઓનલાઇન પરામર્શ બુક કરો",
    offlineTitle: "રૂબરૂ ક્લિનિક પરામર્શ",
    offlineSub: "લુણાવાડા, ગુજરાત ખાતે નાડી પરીક્ષણ અને શારીરિક તપાસ",
    offlineLoc: "લુણાવાડા, મહીસાગર, ગુજરાત ૩૮૯૨૩૦",
    offlineTiming: "સોમ – શનિ: સાંજે ૫:૦૦ થી ૮:૩૦ & રવિ: સવારે ૯:૩૦ થી ૧:૦૦",
    offlineNote: "શારીરિક તપાસ અને શાસ્ત્રીય નાડી પરીક્ષણ સહિત • ₹૫૦૦",
    offlineBtn: "ક્લિનિક મુલાકાત બુક કરો",

    howBadge: "સરળ બુકિંગ પ્રક્રિયા",
    howHeading: "એપોઇન્ટમેન્ટ બુકિંગ કેવી રીતે કામ કરે છે",
    howSub: "બુકિંગથી લઈને પરામર્શ સુધીના ચાર સરળ પગલાં.",
    how1Title: "૧. પરામર્શ પ્રકાર પસંદ કરો",
    how1Desc: "ઓનલાઇન વિડીયો કોલ (₹૬૦૦) અથવા લુણાવાડા ક્લિનિક (₹૫૦૦) પસંદ કરો.",
    how2Title: "૨. તારીખ અને સમય પસંદ કરો",
    how2Desc: "તમારી અનુકૂળ તારીખ અને ઉપલબ્ધ સમય સ્લોટ પસંદ કરો.",
    how3Title: "૩. વિગતો ભરી કન્ફર્મ કરો",
    how3Desc: "તમારી માહિતી દાખલ કરી સુરક્ષિત પેમેન્ટ દ્વારા બુકિંગ પૂર્ણ કરો.",
    how4Title: "૪. પરામર્શ મેળવો",
    how4Desc: "બુકિંગ કન્ફર્મેશન મેળવો અને તમારી ભાષામાં ડૉ. અપેક્ષા સાથે ચર્ચા કરો.",

    eduBadge: "શૈક્ષણિક લાયકાત",
    eduHeading: "શિક્ષણ અને શૈક્ષણિક લાયકાતો",
    eduSub: "વ્યક્તિગત આયુર્વેદિક આરોગ્ય સંભાળ પાછળની શૈક્ષણિક શ્રેષ્ઠતા અને વ્યાવસાયિક તાલીમ.",
    edu1Title: "BAMS — બેચલર ઓફ આયુર્વેદિક મેડિસિન એન્ડ સર્જરી",
    edu1Role: "મુખ્ય તબીબી પદવી",
    edu1Inst: "માન્ય આયુર્વેદિક મેડિકલ યુનિવર્સિટી (ગુજરાત • સંસ્થા અને વર્ષ અપડેટ માટે)",
    edu1Desc: "અષ્ટાંગ હૃદય, ચરક સંહિતા, દ્રવ્યગુણ, રોગ નિદાન અને નાડી પરીક્ષણનું સઘન તબીબી શિક્ષણ.",
    edu2Title: "આયુષ મેડિકલ ઓફિસર — જાહેર આરોગ્ય સેવા",
    edu2Role: "૪+ વર્ષનો ક્લિનિકલ અનુભવ",
    edu2Inst: "સરકારી પ્રાથમિક આરોગ્ય કેન્દ્ર (PHC), ગુજરાત",
    edu2Desc: "પાચન, સાંધા, મહિલા સ્વાસ્થ્ય અને દૈનિક આરોગ્ય સમસ્યાઓના દર્દીઓની પ્રાથમિક સારવારનો જમીની અનુભવ.",

    certBadge: "પ્રમાણપત્રો અને સિદ્ધિઓ",
    certHeading: "પ્રમાણપત્રો અને વ્યાવસાયિક સિદ્ધિઓ",
    certSub: "માન્યતા પ્રાપ્ત લાયકાતો અને સતત વ્યાવસાયિક વિકાસ.",
    certViewBtn: "પ્રમાણપત્ર જુઓ",
    certVerifiedNote: "ચકાસાયેલ લાયકાતો અને દસ્તાવેજ પ્રીવ્યુ માટે તૈયાર પ્લેસહોલ્ડર્સ.",

    feedbackBadge: "દર્દી વિશ્વાસ અને સંભાળ",
    feedbackHeading: "અમારા દર્દીઓનો વિશ્વાસ",
    feedbackDesc: "વ્યક્તિગત આયુર્વેદિક સંભાળ પ્રત્યેની અમારી પ્રતિબદ્ધતા દર્શાવતા વાસ્તવિક અનુભવો.",
    feedbackEmptyTitle: "તમારો પરામર્શ અનુભવ શેર કરો",
    feedbackEmptyDesc: "દર્દીઓની સંમતિ અને ડૉ. અપેક્ષા પટેલની ચકાસણી પછી જ સાચા પ્રતિભાવો અહીં પ્રકાશિત કરવામાં આવે છે.",
    feedbackShareBtn: "તમારો અનુભવ શેર કરો",
    feedbackPillar1: "બનાવટી સ્ટાર રેટિંગ નથી",
    feedbackPillar2: "સંમતિ-આધારિત પ્રકાશન",
    feedbackPillar3: "પારદર્શક ક્લિનિકલ ધોરણો",
    feedbackInvite: "શું તમે ડૉ. અપેક્ષા પટેલની સારવાર લીધી છે? તમારો સાચો અનુભવ શેર કરો.",
    fbModalTitle: "તમારો પરામર્શ અનુભવ શેર કરો",
    fbModalSub: "તમારો સાચો અનુભવ અન્ય પરિવારોને મદદરૂપ થાય છે અને સંમતિ સાથે સબમિટ કરતાં જ વેબસાઇટ પર દેખાય છે.",
    fbNameLabel: "તમારું નામ (ખાનગી રહેશે, જાહેરમાં દેખાશે નહીં) *",
    fbPhoneLabel: "નોંધાયેલ મોબાઇલ નંબર (વૈકલ્પિક, ખાનગી રહેશે)",
    fbModeLabel: "પરામર્શનો પ્રકાર *",
    fbFocusLabel: "સ્વાસ્થ્ય વિષય *",
    fbRatingLabel: "અનુભવ રેટિંગ (વૈકલ્પિક)",
    fbMessageLabel: "તમારો પરામર્શ અનુભવ *",
    fbShowNameLabel: "આ પ્રતિભાવ સાથે મારું નામ જાહેરમાં બતાવો (નામ છુપાવવા માટે અનચેક રાખો).",
    fbConsentLabel: "હું ખાતરી આપું છું કે આ મારો સાચો અનુભવ છે અને ચકાસણી બાદ વેબસાઇટ પર પ્રકાશિત કરવાની સંમતિ આપું છું.",
    fbSubmitBtn: "પ્રતિભાવ મોકલો",
    fbWhatsAppAlt: "WhatsApp દ્વારા અનુભવ મોકલો",
    fbSuccessTitle: "તમારો પ્રતિભાવ મોકલવા બદલ આભાર",
    fbSuccessMsg: "તમારો અનુભવ 'અમારા દર્દીઓનો વિશ્વાસ' વિભાગમાં લાઇવ પ્રકાશિત થઈ ગયો છે.",
    fbErrName: "કૃપા કરીને તમારું નામ અથવા ટૂંકાક્ષર દાખલ કરો.",
    fbErrMsg: "કૃપા કરીને તમારો પ્રતિભાવ લખો.",
    fbErrBanned: "તમારા પ્રતિભાવમાં પ્રતિબંધિત અથવા અયોગ્ય શબ્દો છે. કૃપા કરીને શિષ્ટ ભાષાનો ઉપયોગ કરો.",
    fbErrConsent: "કૃપા કરીને પ્રતિભાવ પ્રકાશિત કરવા માટે સંમતિ બોક્સ પર ટિક કરો.",
    prakritiHomeTitle: "શું તમે તમારી પ્રકૃતિ જાણવા માંગો છો?",
    prakritiHomeDesc: "૬૦ સેકન્ડની પ્રકૃતિ (વાત · પિત્ત · કફ) સ્વ-ચકાસણી કરો અને તેનું પરિણામ સીધું એપોઇન્ટમેન્ટમાં જોડો.",
    prakritiHomeBtn: "૬૦-સેકન્ડ પ્રકૃતિ તપાસ",
    postConsult1Title: "ડિજિટલ પ્રિસ્ક્રિપ્શન PDF",
    postConsult1Desc: "દરેક પરામર્શ બાદ સ્પષ્ટ માત્રા અને શાસ્ત્રીય ઔષધ માર્ગદર્શન.",
    postConsult2Title: "ઘરના રસોડા મુજબ પથ્ય આહાર",
    postConsult2Desc: "તમારી પ્રકૃતિ અનુસાર વ્યક્તિગત પથ્ય-અપથ્ય આહાર અને દિનચર્યા યોજના.",
    postConsult3Title: "પારદર્શક સારવાર (કોઈ ફરજિયાત કિટ નહીં)",
    postConsult3Desc: "ફીમાં ડૉક્ટર પરામર્શ સામેલ છે; દવાઓ નજીકના મેડિકલ સ્ટોરમાંથી લઈ શકાય છે.",
    nextSlotPrefix: "આગળનો ઉપલબ્ધ સમય:",

    faqBadge: "વારંવાર પૂછાતા પ્રશ્નો",
    faqHeading: "સામાન્ય પ્રશ્નોના સ્પષ્ટ જવાબો",
    faqSub: "એપોઇન્ટમેન્ટ, ફી, રિપોર્ટ્સ અને પરામર્શ અંગેની સંપૂર્ણ માહિતી.",

    formBadge: "એપોઇન્ટમેન્ટ બુકિંગ",
    formHeading: "ડૉ. અપેક્ષા પટેલ સાથે એપોઇન્ટમેન્ટ બુક કરો",
    formSub: "તમારો પરામર્શ પ્રકાર, તારીખ અને ઉપલબ્ધ સમય પસંદ કરો. તમારી વિગતો સંપૂર્ણ ગોપનીય રહેશે.",
    formModeTitle: "પગલું ૧: પરામર્શ પ્રકાર *",
    formModeOnline: "ઓનલાઇન વિડીયો પરામર્શ",
    formModeOnlineFee: "₹૬૦૦ • Google Meet / WhatsApp વિડીયો",
    formModeOffline: "રૂબરૂ ક્લિનિક મુલાકાત (લુણાવાડા)",
    formModeOfflineFee: "₹૫૦૦ • લુણાવાડા, મહીસાગર ક્લિનિક",
    formStep2: "પગલું ૨: તારીખ અને ઉપલબ્ધ સમય સ્લોટ *",
    formStepCategory: "સ્વાસ્થ્ય વિષય *",
    formStep3: "પગલું ૨: ઉપલબ્ધ સમય સ્લોટ *",
    formStep4: "પગલું ૩: દર્દીની વિગતો *",
    formStepReason: "પગલું ૪: પરામર્શનું ટૂંકું કારણ *",
    formStepReview: "પગલું ૫: બુકિંગ વિગતો તપાસો",
    formStepPayment: "પગલું ૬: સુરક્ષિત પેમેન્ટ",
    lblName: "પૂરું નામ *",
    phName: "દા.ત. રમેશભાઈ પટેલ",
    intakeBasicTitle: "મૂળભૂત વિગતો",
    lblAge: "ઉંમર (વર્ષ) *",
    phAge: "૦–૧૨૦",
    lblSex: "જાતિ (Sex) *",
    lblAddress: "રહેઠાણનું પૂરું સરનામું *",
    pastHistoryTitle: "અગાઉનો તબીબી ઇતિહાસ (Past Medical History) *",
    pastHistoryDesc: "કૃપા કરીને અગાઉ થયેલી બીમારીઓ કે મહત્વપૂર્ણ સ્વાસ્થ્ય સમસ્યાઓ જણાવો.",
    comorbTitle: "હાલની સહ-બીમારીઓ (Existing Comorbidities) *",
    comorbDesc: "કૃપા કરીને હાલમાં ચાલી રહેલી કોઈપણ તબીબી સ્થિતિ પસંદ કરો.",
    additionalMedTitle: "વધારાની તબીબી માહિતી *",
    lblMedications: "હાલની ચાલુ દવાઓ *",
    lblAllergies: "જાણીતી એલર્જી *",
    lblPhone: "મોબાઇલ નંબર (૧૦ અંક) *",
    phPhone: "૧૦ અંકનો વોટ્સએપ મોબાઇલ નંબર",
    lblEmail: "ઇમેઇલ એડ્રેસ (વૈકલ્પિક)",
    phEmail: "દા.ત. name@example.com",
    lblLang: "પરામર્શ માટે પસંદગીની ભાષા *",
    lblReason: "પરામર્શનું ટૂંકું કારણ *",
    phReason: "તમારા લક્ષણો અથવા સ્વાસ્થ્ય સમસ્યા ટૂંકમાં લખો (ઓછામાં ઓછા ૧૦ અક્ષર)...",
    btnSubmitRequest: "સુરક્ષિત પેમેન્ટ માટે આગળ વધો",
    formNotice: "ગોપનીયતા સૂચના: તમારી અંગત અને તબીબી વિગતો સંપૂર્ણપણે ગોપનીય રાખવામાં આવે છે.",

    slotAvailable: "ઉપલબ્ધ",
    slotBooked: "બુક થયેલ",
    slotOff: "બંધ",
    slotPast: "સમય વીતી ગયો",
    noSlotsTitle: "પસંદ કરેલી તારીખે કોઈ સ્લોટ ઉપલબ્ધ નથી",
    noSlotsDesc: "કૃપા કરીને અન્ય તારીખ પસંદ કરો.",
    errCategoryRequired: "કૃપા કરીને સ્વાસ્થ્ય વિષય પસંદ કરો.",
    errNameRequired: "કૃપા કરીને દર્દીનું પૂરું નામ દાખલ કરો.",
    errAgeInvalid: "કૃપા કરીને ૦ થી ૧૨૦ વર્ષની વચ્ચે માન્ય ઉંમર દાખલ કરો.",
    errSexRequired: "કૃપા કરીને દર્દીની જાતિ પસંદ કરો.",
    errAddressRequired: "કૃપા કરીને પૂરું સરનામું દાખલ કરો (ઓછામાં ઓછા ૧૦ અક્ષર).",
    errPastHistoryRequired: "કૃપા કરીને અગાઉના તબીબી ઇતિહાસમાં ઓછામાં ઓછો એક વિકલ્પ પસંદ કરો (અથવા 'No Previous Medical History').",
    errPastOtherRequired: "કૃપા કરીને અગાઉના તબીબી ઇતિહાસમાં 'Other' ની વિગત લખો.",
    errComorbRequired: "કૃપા કરીને સહ-બીમારીઓમાં ઓછામાં ઓછો એક વિકલ્પ પસંદ કરો (અથવા 'None').",
    errComorbOtherRequired: "કૃપા કરીને સહ-બીમારીઓમાં 'Other' ની વિગત લખો.",
    errMedicationsRequired: "કૃપા કરીને હાલની ચાલુ દવાઓ લખો (અથવા 'None' લખો).",
    errAllergiesRequired: "કૃપા કરીને જાણીતી એલર્જી માટે એક વિકલ્પ પસંદ કરો.",
    errAllergiesDetailsRequired: "કૃપા કરીને તમારી જાણીતી એલર્જીની વિગત લખો અથવા 'No known allergies' પસંદ કરો.",
    errPhoneInvalid: "કૃપા કરીને માન્ય ૧૦ અંકનો ભારતીય મોબાઇલ નંબર દાખલ કરો.",
    errEmailInvalid: "કૃપા કરીને માન્ય ઇમેઇલ દાખલ કરો અથવા ખાલી રાખો.",
    errDatePast: "કૃપા કરીને આજની કે આવનારી તારીખ પસંદ કરો.",
    errSlotRequired: "કૃપા કરીને ઉપલબ્ધ સમય સ્લોટ પસંદ કરો.",
    errReasonRequired: "કૃપા કરીને પરામર્શનું ટૂંકું કારણ લખો (ઓછામાં ઓછા ૧૦ અક્ષર).",
    errServerBooking: "એપોઇન્ટમેન્ટ સેવ થઈ શકી નથી. કૃપા કરીને ફરી પ્રયાસ કરો.",
    loadingReserving: "સ્લોટ રિઝર્વ થઈ રહ્યો છે...",

    ctaHeading: "સંતુલિત સ્વાસ્થ્ય તરફ પહેલું પગલું ભરો",
    ctaSub: "ઘરેબેઠા ઓનલાઇન અથવા લુણાવાડા ક્લિનિક ખાતે ડૉ. અપેક્ષા પટેલ (BAMS) નો પરામર્શ મેળવો.",
    ctaBtnBook: "એપોઇન્ટમેન્ટ બુક કરો",
    ctaBtnWhatsApp: "વોટ્સએપ પર સંપર્ક",
    nhBadge: "૧૦૦% શાસ્ત્રીય આયુર્વેદિક સંભાળ",
    nhStamp: "પ્રાચીન જ્ઞાન · આધુનિક સંભાળ",
    nhLeftWord: "પ્રકૃતિ",
    nhRightWord: "ઉપચાર",
    nhTagline: "સ્વસ્થ આવતીકાલ માટે પ્રાચીન આયુર્વેદ",
    nhCta: "આયુર્વેદ સેવાઓ જુઓ",
    nhSub: "સંતુલન · ઊર્જા · રોગપ્રતિકારક શક્તિ",
    nhCard1Title: "રોગપ્રતિકારક શક્તિ અને સ્ફૂર્તિ",
    nhCard1Desc: "દૈનિક સ્વાસ્થ્ય માટે કુદરતી ઔષધિઓ અને દિનચર્યા.",
    nhCard2Title: "શુદ્ધ શાસ્ત્રીય ઔષધિઓ",
    nhCard2Desc: "BAMS વિજ્ઞાન આધારિત મૂળભૂત માર્ગદર્શન.",
    nhTrust1: "૧૦૦% શાસ્ત્રીય ઔષધિ",
    nhTrust2: "BAMS ડૉક્ટર માર્ગદર્શન",
    nhTrust3: "સુરક્ષિત દૈનિક સંભાળ",
    woBadge: "અમારી સેવાઓ",
    woHeading: "શ્રેષ્ઠ જીવન માટે આયુર્વેદની શક્તિનો અનુભવ કરો",
    wo1Title: "શાસ્ત્રીય ઔષધ યોજના",
    wo1Desc: "તમારી પ્રકૃતિ અને પાચન શક્તિને અનુરૂપ વ્યક્તિગત શાસ્ત્રીય ઔષધિઓ.",
    wo2Title: "વ્યક્તિગત પરામર્શ",
    wo2Desc: "ઘરેબેઠા ઓનલાઈન અથવા લુણાવાડા ક્લિનિકમાં BAMS ડૉક્ટર સાથે શાંતિપૂર્ણ મુલાકાત.",
    wo3Title: "જીવનશૈલી માર્ગદર્શન",
    wo3Desc: "ઘરના રસોડાના આહાર, દિનચર્યા અને ગાઢ ઊંઘ માટે વ્યવહારુ આદતો.",
    wo4Title: "સાંધા અને સ્ફૂર્તિ સંભાળ",
    wo4Desc: "મૂળભૂત વાત સંતુલન, સાંધાની સરળતા અને હર્બલ તેલ ઉપચાર માર્ગદર્શન.",
    woBtnMore: "વધુ જાણો",
    woBtnBook: "પરામર્શ બુક કરો",
    svcTrust1: "વિશ્વસનીય સંભાળ",
    svcTrust2: "સમગ્રલક્ષી અભિગમ",
    svcTrust3: "અનુભવી માર્ગદર્શન",
    svcExploreBtn: "અમારી સેવાઓ જુઓ",
    contactBadge: "સંપર્ક અને ક્લિનિક સ્થાન",
    contactHeading: "અમારા ક્લિનિક ડેસ્કનો સંપર્ક કરો",
    contactSub: "એપોઇન્ટમેન્ટ પૂછપરછ, સરનામું અથવા મેડિકલ રિપોર્ટ મોકલવા માટે.",
    disclaimerTitle: "તબીબી ડિસ્ક્લેમર અને સૂચના",
    disclaimerClose: "બંધ કરો",
    privacyTitle: "દર્દી ગોપનીયતા નીતિ",
    privacyClose: "બંધ કરો"
  },

  hi: {
    langName: "हिन्दी",
    topNotice: "आयुष मेडिकल ऑफिसर • सरकारी प्राथमिक स्वास्थ्य केंद्र (PHC), गुजरात • ४+ वर्ष अनुभव",
    navHome: "होम",
    navAbout: "डॉक्टर परिचय",
    navServices: "सेवाएं",
    navOnline: "ऑनलाइन परामर्श",
    navOffline: "क्लिनिक विजिट",
    navReviews: "मरीज प्रतिक्रिया",
    navFaq: "प्रश्नोत्तरी",
    navContact: "संपर्क",
    btnBookNow: "अपॉइंटमेंट बुक करें",
    btnCardBook: "बुक करें",
    btnWhatsApp: "व्हाट्सएप",
    myBookingsLabel: "मेरी बुकिंग",

    heroBadge: "व्यक्तिगत आयुर्वेदिक स्वास्थ्य देखभाल",
    heroHeading: "बेहतर स्वास्थ्य की आपकी यात्रा एक ऐसी डॉक्टर से शुरू होती है जो ध्यान से सुनती हैं।",
    heroDesc: "डॉ. अपेक्षा पटेल के साथ पारंपरिक आयुर्वेदिक सिद्धांतों और करुणामय, रोगी-केंद्रित देखभाल का अनुभव करें।",
    heroGovtTag: "BAMS • ४+ वर्षों का अनुभव • सरकारी PHC आयुष मेडिकल ऑफिसर अनुभव • भारतभर में ऑनलाइन और लूणावाडा में प्रत्यक्ष परामर्श।",
    heroBtnBook: "अपॉइंटमेंट बुक करें",
    heroBtnMeet: "डॉ. अपेक्षा से मिलें",
    heroStat1Val: "४+ वर्ष",
    heroStat1Lbl: "क्लिनिकल अनुभव",
    heroStat2Val: "सरकारी PHC",
    heroStat2Lbl: "आयुष मेडिकल ऑफिसर",
    heroStat3Val: "BAMS",
    heroStat3Lbl: "आयुर्वेदिक चिकित्सक",
    heroStat4Val: "हाइब्रिड OPD",
    heroStat4Lbl: "लूणावाडा",

    qiHoursTitle: "OPD और वीडियो समय",
    qiHoursLine1: "सोम – शनि: शाम 5:00 – 8:30",
    qiHoursLine2: "रविवार: सुबह 9:30 – 1:00",
    qiHoursNote: "प्रतिदिन ऑनलाइन वीडियो परामर्श स्लॉट उपलब्ध।",
    qiHoursLink: "क्लिनिक समय और पता",
    qiFeesTitle: "परामर्श शुल्क",
    qiOnlineLbl: "ऑनलाइन वीडियो कॉल",
    qiClinicLbl: "लूणावाडा क्लिनिक विजिट",
    qiLangsNote: "गुजराती, हिंदी और अंग्रेज़ी में परामर्श",
    qiFeesLink: "ऑनलाइन परामर्श प्रक्रिया",
    qiDeskTitle: "डायरेक्ट क्लिनिक डेस्क",
    qiDeskSub: "अपॉइंटमेंट पूछताछ के लिए कॉल या व्हाट्सएप करें। आपातकाल में 108 डायल करें।",
    qiDeskLink: "अपॉइंटमेंट बुक करें",
    prakritiBadge: "आयुर्वेदिक स्व-मूल्यांकन",
    prakritiHeading: "अपनी प्रकृति (दोष प्रवृत्ति) जानें",
    prakritiSub: "परामर्श से पहले अपनी प्रमुख दोष प्रवृत्ति समझने के लिए ४ आसान प्रश्नों के उत्तर दें।",

    introBadge: "डॉक्टर परिचय और योग्यता",
    introHeading: "शास्त्रीय आयुर्वेद पर आधारित सहानुभूतिपूर्ण और मूल-कारण उपचार",
    introDegree: "BAMS – बैचलर ऑफ आयुर्वेदिक मेडिसिन एंड सर्जरी",
    introBio1: "डॉ. अपेक्षा पटेल एक अनुभवी आयुर्वेदिक चिकित्सक हैं जो रोगी-केंद्रित और बीमारी के मूल कारण के निवारण के लिए समर्पित हैं। गुजरात के सरकारी PHC में आयुष मेडिकल ऑफिसर के रूप में सेवा देने के बाद उनके पास विविध रोगों के निदान का गहरा अनुभव है।",
    introBio2: "उनका चिकित्सा दर्शन केवल लक्षणों को दबाने के बजाय रोगी की प्रकृति, अग्नि, दिनचर्या और पथ्य-अपथ्य आहार को संतुलित करना है।",
    introBtnStory: "अपनी डॉक्टर को जानें",

    servicesBadge: "परामर्श सेवाएं",
    servicesHeading: "व्यक्तिगत आयुर्वेदिक परामर्श",
    servicesSub: "आपकी शारीरिक प्रकृति और स्वास्थ्य इतिहास के अनुसार नैतिक एवं प्रामाणिक मार्गदर्शन।",

    whyBadge: "विश्वसनीय आयुर्वेद देखभाल",
    whyHeading: "मरीज आयुर्वेद अपेक्षा को क्यों चुनते हैं",
    whySub: "पारदर्शिता, चिकित्सा नैतिकता और गुजराती, हिन्दी व अंग्रेजी में सहज संवाद।",
    why1Title: "४+ वर्षों का क्लिनिकल अनुभव",
    why1Desc: "सार्वजनिक स्वास्थ्य केंद्रों और क्लिनिक में विभिन्न रोगों के रोगियों के परीक्षण और उपचार का ठोस अनुभव।",
    why2Title: "सरकारी PHC सेवा अनुभव",
    why2Desc: "गुजरात के सरकारी प्राथमिक स्वास्थ्य केंद्र में आयुष मेडिकल ऑफिसर के रूप में जमीनी सेवा।",
    why3Title: "मान्यता प्राप्त BAMS डिग्री",
    why3Desc: "आयुर्वेदिक मेडिसिन एंड सर्जरी में औपचारिक शिक्षा, नाड़ी परीक्षा और शास्त्रीय औषधि ज्ञान।",
    why4Title: "व्यक्तिगत उपचार योजना",
    why4Desc: "कोई सामान्य दवा किट नहीं; हर रोगी की प्रकृति के अनुसार विशेष आहार और उपचार।",
    why5Title: "धैर्यपूर्वक रोगी देखभाल",
    why5Desc: "पूरी बात सुनना, बीमारी के मूल कारण की सरल व्याख्या और व्यावहारिक मार्गदर्शन।",
    why6Title: "गुजराती, हिन्दी और अंग्रेजी",
    why6Desc: "अपनी पसंदीदा भाषा में सहजता से परामर्श लें ताकि आप खुलकर अपनी बात कह सकें।",
    why7Title: "पारदर्शी परामर्श शुल्क",
    why7Desc: "स्पष्ट शुल्क (ऑनलाइन ₹६०० • क्लिनिक ₹५००) — बिना किसी छिपे शुल्क या अनिवार्य दवा किट के।",
    why8Title: "सुरक्षित बुकिंग व गोपनीयता",
    why8Desc: "सुरक्षित Razorpay भुगतान, आधिकारिक PDF रसीद और पूर्णतः गोपनीय स्वास्थ्य रिकॉर्ड।",

    modesBadge: "परामर्श विकल्प",
    modesHeading: "ऑनलाइन एवं प्रत्यक्ष परामर्श",
    modesSub: "घर बैठे वीडियो कॉल द्वारा या लूणावाडा क्लिनिक में प्रत्यक्ष परामर्श चुनें।",
    onlineTitle: "ऑनलाइन वीडियो परामर्श",
    onlineSub: "भारत या विदेश में कहीं से भी सुविधाजनक परामर्श",
    onlineStep1: "ऑनलाइन विकल्प, तिथि और उपलब्ध समय स्लॉट चुनें",
    onlineStep2: "परामर्श शुल्क (₹६००) का सुरक्षित ऑनलाइन भुगतान करें",
    onlineStep3: "Google Meet या WhatsApp वीडियो पर १-ऑन-१ परामर्श करें",
    onlineStep4: "व्हाट्सएप/ईमेल पर डिजिटल पर्चा और आहार योजना प्राप्त करें",
    onlineBtn: "ऑनलाइन परामर्श बुक करें",
    offlineTitle: "प्रत्यक्ष क्लिनिक परामर्श",
    offlineSub: "लूणावाडा, गुजरात में नाड़ी परीक्षण एवं शारीरिक जांच",
    offlineLoc: "लूणावाडा, महीसागर, गुजरात ३८९२३०",
    offlineTiming: "सोम – शनि: शाम ५:०० से ८:३० व रवि: प्रातः ९:३० से १:००",
    offlineNote: "शारीरिक परीक्षण और शास्त्रीय नाड़ी परीक्षा सहित • ₹५००",
    offlineBtn: "क्लिनिक विजिट बुक करें",

    howBadge: "सरल बुकिंग प्रक्रिया",
    howHeading: "अपॉइंटमेंट बुकिंग कैसे काम करती है",
    howSub: "बुकिंग से परामर्श तक चार सरल चरण।",
    how1Title: "१. परामर्श प्रकार चुनें",
    how1Desc: "ऑनलाइन वीडियो कॉल (₹६००) या लूणावाडा क्लिनिक विजिट (₹५००) चुनें।",
    how2Title: "२. तिथि और समय चुनें",
    how2Desc: "अपनी सुविधानुसार तिथि और उपलब्ध समय स्लॉट का चयन करें।",
    how3Title: "३. विवरण भरकर कन्फर्म करें",
    how3Desc: "अपनी जानकारी दर्ज करें और सुरक्षित भुगतान के साथ बुकिंग पूरी करें।",
    how4Title: "४. परामर्श प्राप्त करें",
    how4Desc: "पुष्टि प्राप्त करें और अपनी पसंदीदा भाषा में डॉ. अपेक्षा से परामर्श लें।",

    eduBadge: "शैक्षणिक योग्यता",
    eduHeading: "शिक्षा एवं शैक्षणिक योग्यताएं",
    eduSub: "व्यक्तिगत आयुर्वेदिक स्वास्थ्य देखभाल के पीछे की शैक्षणिक उत्कृष्टता और व्यावसायिक प्रशिक्षण।",
    edu1Title: "BAMS — बैचलर ऑफ आयुर्वेदिक मेडिसिन एंड सर्जरी",
    edu1Role: "प्रमुख चिकित्सा उपाधि",
    edu1Inst: "मान्यता प्राप्त आयुर्वेदिक चिकित्सा विश्वविद्यालय (गुजरात • संस्थान व वर्ष अपडेट हेतु)",
    edu1Desc: "अष्टांग हृदय, चरक संहिता, द्रव्यगुण विज्ञान, रोग निदान और नाड़ी परीक्षा का गहन चिकित्सा प्रशिक्षण।",
    edu2Title: "आयुष मेडिकल ऑफिसर — जन स्वास्थ्य सेवा",
    edu2Role: "४+ वर्षों का क्लिनिकल अनुभव",
    edu2Inst: "सरकारी प्राथमिक स्वास्थ्य केंद्र (PHC), गुजरात",
    edu2Desc: "पाचन, जोड़ों के दर्द, महिला स्वास्थ्य और जीवनशैली से जुड़े रोगियों के प्रत्यक्ष उपचार का अनुभव।",

    certBadge: "प्रमाणपत्र एवं उपलब्धियां",
    certHeading: "प्रमाणपत्र एवं व्यावसायिक उपलब्धियां",
    certSub: "मान्यता प्राप्त योग्यताएं और निरंतर व्यावसायिक विकास।",
    certViewBtn: "प्रमाणपत्र देखें",
    certVerifiedNote: "सत्यापित योग्यताएं एवं दस्तावेज़ पूर्वावलोकन के लिए प्लेसहोल्डर।",

    feedbackBadge: "रोगी विश्वास एवं देखभाल",
    feedbackHeading: "हमारे रोगियों का विश्वास",
    feedbackDesc: "व्यक्तिगत आयुर्वेदिक देखभाल के प्रति हमारी प्रतिबद्धता को दर्शाने वाले वास्तविक अनुभव।",
    feedbackEmptyTitle: "अपना परामर्श अनुभव साझा करें",
    feedbackEmptyDesc: "रोगियों की स्पष्ट सहमति और डॉ. अपेक्षा पटेल द्वारा सत्यापन के बाद ही वास्तविक अनुभव यहाँ प्रकाशित किए जाते हैं।",
    feedbackShareBtn: "अपना अनुभव साझा करें",
    feedbackPillar1: "कोई बनावटी स्टार रेटिंग नहीं",
    feedbackPillar2: "सहमति-आधारित प्रकाशन",
    feedbackPillar3: "पारदर्शी चिकित्सा मानक",
    feedbackInvite: "क्या आपने डॉ. अपेक्षा पटेल से परामर्श लिया है? अपना वास्तविक अनुभव साझा करें।",
    fbModalTitle: "अपना परामर्श अनुभव साझा करें",
    fbModalSub: "आपका वास्तविक अनुभव अन्य परिवारों की मदद करता है और सहमति के साथ सबमिट करते ही वेबसाइट पर दिखाई देता है।",
    fbNameLabel: "आपका नाम (गोपनीय रहेगा, सार्वजनिक रूप से नहीं दिखेगा) *",
    fbPhoneLabel: "मोबाइल नंबर (वैकल्पिक, गोपनीय रहेगा)",
    fbModeLabel: "परामर्श का प्रकार *",
    fbFocusLabel: "स्वास्थ्य विषय *",
    fbRatingLabel: "परामर्श अनुभव रेटिंग (वैकल्पिक)",
    fbMessageLabel: "आपका परामर्श अनुभव *",
    fbShowNameLabel: "इस समीक्षा के साथ मेरा नाम सार्वजनिक रूप से दिखाएं (नाम छिपाने के लिए अनचेक छोड़ें)।",
    fbConsentLabel: "मैं पुष्टि करता/करती हूँ कि यह मेरा वास्तविक अनुभव है और सत्यापन के बाद इसे वेबसाइट पर प्रकाशित करने की सहमति देता/देती हूँ।",
    fbSubmitBtn: "समीक्षा सबमिट करें",
    fbWhatsAppAlt: "WhatsApp द्वारा अनुभव साझा करें",
    fbSuccessTitle: "अनुभव साझा करने के लिए धन्यवाद",
    fbSuccessMsg: "आपका अनुभव 'हमारे रोगियों का विश्वास' अनुभाग में लाइव प्रकाशित हो गया है।",
    fbErrName: "कृपया अपना नाम या संक्षिप्त नाम दर्ज करें।",
    fbErrMsg: "कृपया अपना परामर्श अनुभव लिखें।",
    fbErrBanned: "आपकी समीक्षा में प्रतिबंधित या अनुचित शब्द हैं। कृपया सम्मानजनक भाषा का प्रयोग करें।",
    fbErrConsent: "कृपया अपनी समीक्षा प्रकाशित करने के लिए सहमति बॉक्स पर टिक करें।",
    prakritiHomeTitle: "क्या आप अपनी प्रकृति जानना चाहते हैं?",
    prakritiHomeDesc: "६० सेकंड की प्रकृति (वात · पित्त · कफ) जांच करें और परिणाम सीधे अपनी बुकिंग में जोड़ें।",
    prakritiHomeBtn: "६०-सेकंड प्रकृति जांच",
    postConsult1Title: "डिजिटल प्रिस्क्रिप्शन PDF",
    postConsult1Desc: "प्रत्येक परामर्श के बाद स्पष्ट खुराक और शास्त्रीय औषधि मार्गदर्शन।",
    postConsult2Title: "घरेलू पथ्य-अपथ्य आहार योजना",
    postConsult2Desc: "आपकी प्रकृति के अनुसार व्यावहारिक खान-पान और दिनचर्या सलाह।",
    postConsult3Title: "पारदर्शी परामर्श (कोई अनिवार्य किट नहीं)",
    postConsult3Desc: "शुल्क केवल चिकित्सक परामर्श के लिए है; दवाइयां आप विश्वसनीय स्टोर से ले सकते हैं।",
    nextSlotPrefix: "अगला उपलब्ध स्लॉट:",

    faqBadge: "सामान्य प्रश्न",
    faqHeading: "अक्सर पूछे जाने वाले प्रश्नों के उत्तर",
    faqSub: "अपॉइंटमेंट, शुल्क, मेडिकल रिपोर्ट और परामर्श से जुड़ी सभी जानकारी।",

    formBadge: "अपॉइंटमेंट बुकिंग",
    formHeading: "डॉ. अपेक्षा पटेल के साथ परामर्श बुक करें",
    formSub: "नीचे अपना परामर्श प्रकार, तिथि और उपलब्ध स्लॉट चुनें। आपकी सभी जानकारी पूर्णतः गोपनीय रखी जाती है।",
    formModeTitle: "चरण १: परामर्श का प्रकार *",
    formModeOnline: "ऑनलाइन वीडियो परामर्श",
    formModeOnlineFee: "₹६०० • Google Meet / WhatsApp वीडियो",
    formModeOffline: "प्रत्यक्ष क्लिनिक विजिट (लूणावाडा)",
    formModeOfflineFee: "₹५०० • लूणावाडा, महीसागर क्लिनिक",
    formStep2: "चरण २: तिथि और उपलब्ध समय स्लॉट *",
    formStepCategory: "स्वास्थ्य श्रेणी *",
    formStep3: "चरण २: उपलब्ध समय स्लॉट *",
    formStep4: "चरण ३: रोगी विवरण *",
    formStepReason: "चरण ४: परामर्श का संक्षिप्त कारण *",
    formStepReview: "चरण ५: बुकिंग विवरण की समीक्षा करें",
    formStepPayment: "चरण ६: सुरक्षित भुगतान",
    lblName: "पूरा नाम *",
    phName: "जैसे रमेशभाई पटेल",
    intakeBasicTitle: "बुनियादी विवरण",
    lblAge: "आयु (वर्ष) *",
    phAge: "०–१२०",
    lblSex: "लिंग (Sex) *",
    lblAddress: "निवास का पूरा पता *",
    pastHistoryTitle: "पूर्व चिकित्सीय इतिहास (Past Medical History) *",
    pastHistoryDesc: "कृपया किसी भी पिछली बीमारी या महत्वपूर्ण स्वास्थ्य समस्या की जानकारी दें।",
    comorbTitle: "वर्तमान सह-रोग (Existing Comorbidities) *",
    comorbDesc: "कृपया वर्तमान में चल रही किसी भी स्वास्थ्य स्थिति का चयन करें।",
    additionalMedTitle: "अतिरिक्त चिकित्सीय जानकारी *",
    lblMedications: "वर्तमान दवाएं *",
    lblAllergies: "ज्ञात एलर्जी *",
    lblPhone: "मोबाइल नंबर (१० अंक) *",
    phPhone: "१० अंकों का व्हाट्सएप मोबाइल नंबर",
    lblEmail: "ईमेल पता (वैकल्पिक)",
    phEmail: "जैसे name@example.com",
    lblLang: "परामर्श की पसंदीदा भाषा *",
    lblReason: "परामर्श का संक्षिप्त कारण *",
    phReason: "अपने लक्षण या स्वास्थ्य लक्ष्य संक्षेप में लिखें (कम से कम १० अक्षर)...",
    btnSubmitRequest: "सुरक्षित भुगतान के लिए आगे बढ़ें",
    formNotice: "रोगी गोपनीयता: आपकी व्यक्तिगत और चिकित्सीय जानकारी पूर्णतः गोपनीय रखी जाती है।",

    slotAvailable: "उपलब्ध",
    slotBooked: "बुक हो चुका",
    slotOff: "अनुपलब्ध",
    slotPast: "समय समाप्त",
    noSlotsTitle: "चयनित तिथि पर कोई स्लॉट उपलब्ध नहीं है",
    noSlotsDesc: "कृपया अन्य तिथि चुनकर उपलब्ध समय देखें।",
    errCategoryRequired: "कृपया स्वास्थ्य श्रेणी चुनें।",
    errNameRequired: "कृपया रोगी का पूरा नाम दर्ज करें (कम से कम २ अक्षर)।",
    errAgeInvalid: "कृपया ० से १२० वर्ष के बीच मान्य आयु दर्ज करें।",
    errSexRequired: "कृपया रोगी का लिंग चुनें।",
    errAddressRequired: "कृपया पूरा पता दर्ज करें (कम से कम १० अक्षर)।",
    errPastHistoryRequired: "कृपया पूर्व चिकित्सीय इतिहास में कम से कम एक विकल्प चुनें (या 'No Previous Medical History')।",
    errPastOtherRequired: "कृपया पूर्व चिकित्सीय इतिहास में 'Other' का विवरण लिखें।",
    errComorbRequired: "कृपया सह-रोगों में कम से कम एक विकल्प चुनें (या 'None')।",
    errComorbOtherRequired: "कृपया सह-रोगों में 'Other' का विवरण लिखें।",
    errMedicationsRequired: "कृपया वर्तमान दवाएं दर्ज करें (या 'None' लिखें)।",
    errAllergiesRequired: "कृपया ज्ञात एलर्जी के लिए एक विकल्प चुनें।",
    errAllergiesDetailsRequired: "कृपया अपनी एलर्जी का विवरण लिखें या 'No known allergies' चुनें।",
    errPhoneInvalid: "कृपया मान्य १० अंकों का भारतीय मोबाइल नंबर दर्ज करें।",
    errEmailInvalid: "कृपया मान्य ईमेल पता दर्ज करें या खाली छोड़ें।",
    errDatePast: "कृपया आज की या आने वाली तिथि चुनें।",
    errSlotRequired: "कृपया उपलब्ध समय स्लॉट चुनें।",
    errReasonRequired: "कृपया परामर्श का संक्षिप्त कारण लिखें (कम से कम १० अक्षर)।",
    errServerBooking: "अपॉइंटमेंट सहेजा नहीं जा सका। कृपया पुनः प्रयास करें।",
    loadingReserving: "स्लॉट आरक्षित किया जा रहा है...",

    ctaHeading: "संतुलित स्वास्थ्य की ओर पहला कदम बढ़ाएं",
    ctaSub: "कहीं से भी ऑनलाइन या लूणावाडा क्लिनिक में डॉ. अपेक्षा पटेल (BAMS) से परामर्श लें।",
    ctaBtnBook: "अपॉइंटमेंट बुक करें",
    ctaBtnWhatsApp: "व्हाट्सएप पर संपर्क करें",
    nhBadge: "१००% शास्त्रीय आयुर्वेदिक स्वास्थ्य",
    nhStamp: "प्राचीन ज्ञान · आधुनिक देखभाल",
    nhLeftWord: "प्रकृति",
    nhRightWord: "चिकित्सा",
    nhTagline: "स्वस्थ कल के लिए प्राचीन आयुर्वेद",
    nhCta: "आयुर्वेद सेवाएँ देखें",
    nhSub: "संतुलन · ऊर्जा · रोग प्रतिरोधक क्षमता",
    nhCard1Title: "रोग प्रतिरोधक क्षमता व स्फूर्ति",
    nhCard1Desc: "दैनिक स्वास्थ्य के लिए प्राकृतिक जड़ी-बूटियाँ और दिनचर्या।",
    nhCard2Title: "शुद्ध शास्त्रीय औषधियाँ",
    nhCard2Desc: "BAMS चिकित्सा विज्ञान आधारित मूल कारण परामर्श।",
    nhTrust1: "१००% शास्त्रीय औषधि",
    nhTrust2: "BAMS डॉक्टर मार्गदर्शन",
    nhTrust3: "सुरक्षित दैनिक देखभाल",
    woBadge: "हमारी सेवाएँ",
    woHeading: "बेहतर जीवन के लिए आयुर्वेद की शक्ति का अनुभव करें",
    wo1Title: "शास्त्रीय औषधि योजना",
    wo1Desc: "आपकी प्रकृति और पाचन अग्नि के अनुरूप व्यक्तिगत शास्त्रीय जड़ी-बूटियाँ।",
    wo2Title: "व्यक्तिगत परामर्श",
    wo2Desc: "कहीं से भी ऑनलाइन या लूणावाडा क्लिनिक में BAMS डॉक्टर के साथ 1-ऑन-1 परामर्श।",
    wo3Title: "जीवनशैली मार्गदर्शन",
    wo3Desc: "दैनिक दिनचर्या, बेहतर नींद और घरेलू आहार से जुड़े व्यावहारिक सुझाव।",
    wo4Title: "जोड़ों व स्फूर्ति देखभाल",
    wo4Desc: "मूल वात संतुलन, गतिशीलता सहायता और प्राकृतिक हर्बल तेल मार्गदर्शन।",
    woBtnMore: "अधिक जानें",
    woBtnBook: "परामर्श बुक करें",
    svcTrust1: "विश्वसनीय देखभाल",
    svcTrust2: "समग्र दृष्टिकोण",
    svcTrust3: "विशेषज्ञ मार्गदर्शन",
    svcExploreBtn: "हमारी सेवाएँ देखें",
    contactBadge: "संपर्क और क्लिनिक पता",
    contactHeading: "हमारे परामर्श केंद्र से जुड़ें",
    contactSub: "अपॉइंटमेंट सहायता, क्लिनिक दिशा-निर्देश या रिपोर्ट साझा करने के लिए।",
    disclaimerTitle: "चिकित्सीय अस्वीकरण",
    disclaimerClose: "बंद करें",
    privacyTitle: "रोगी गोपनीयता नीति",
    privacyClose: "बंद करें"
  }
};

// ============================================================
// CONSULTATION SERVICES & FAQS
// ============================================================
const SERVICES_DATA = [
  {
    id: "general",
    icon: "stethoscope",
    category: "General Health & Wellness",
    image: "assets/botanical/svc-general-tulsi-amla.webp?v=2",
    alt: "Ayurvedic consultation table with gentle wrist pulse assessment and brass bowl of fresh Tulsi and Amla",
    title: {
      en: "General Ayurvedic Consultation & Wellness",
      gu: "સામાન્ય આયુર્વેદિક પરામર્શ અને વેલનેસ",
      hi: "सामान्य आयुर्वेदिक परामर्श एवं वेलनेस"
    },
    desc: {
      en: "Comprehensive evaluation combining Prakriti analysis, Agni assessment, Dinacharya (daily routine), Ritucharya (seasonal care), and tailored Pathya-Apathya nutrition.",
      gu: "પ્રકૃતિ વિશ્લેષણ, પાચક અગ્નિની ચકાસણી, દિનચર્યા, ઋતુચર્યા અને પથ્ય આહાર દ્વારા સંપૂર્ણ સ્વાસ્થ્ય માર્ગદર્શન.",
      hi: "प्रकृति विश्लेषण, जठराग्नि परीक्षण, दिनचर्या, ऋतुचर्या और अनुकूल खान-पान द्वारा संपूर्ण स्वास्थ्य मार्गदर्शन।"
    },
    idealFor: {
      en: "Fatigue, low immunity, erratic sleep, seasonal imbalances, preventive wellness",
      gu: "શારીરિક થાક, ઓછી રોગપ્રતિકારક શક્તિ, અનિયમિત ઊંઘ, ઋતુજન્ય અસમતુલા",
      hi: "थकान, कमजोर रोग प्रतिरोधक क्षमता, अनिद्रा, मौसमी असंतुलन"
    }
  },
  {
    id: "stress",
    icon: "moon",
    category: "Mental Wellness",
    image: "assets/botanical/svc-stress-brahmi.webp?v=2",
    imagePos: "object-[50%_26%]",
    alt: "Peaceful sleeping sanctuary in warm lamp light with calming Brahmi herbal tea on wooden nightstand",
    title: {
      en: "Stress & Sleep Management",
      gu: "માનસિક તણાવ અને નિદ્રા વ્યવસ્થાપન",
      hi: "तनाव एवं अनिद्रा प्रबंधन"
    },
    desc: {
      en: "Calming Medhya Rasayana protocols, evening wind-down habits, and breathwork to ease mental fatigue and restore restful sleep.",
      gu: "મેધ્ય રસાયણ, શાંત દિનચર્યા અને શાસ્ત્રીય નિયમો દ્વારા માનસિક તણાવ અને અનિદ્રામાં રાહત.",
      hi: "मेध्य रसायन, शांत दिनचर्या और श्वास विधियों द्वारा तनाव व अनिद्रा से प्राकृतिक राहत।"
    },
    idealFor: {
      en: "Disturbed sleep, mental burnout, restlessness, work stress",
      gu: "ઊંઘ ન આવવી, માનસિક થાક, અશાંતિ",
      hi: "नींद न आना, मानसिक थकान, बेचैनी"
    }
  },
  {
    id: "joint",
    icon: "activity",
    category: "Musculoskeletal",
    image: "assets/botanical/svc-joint-herbal-oil.webp?v=2",
    alt: "Ayurvedic warm herbal oil and potli compress therapy gently applied to a knee joint",
    title: {
      en: "Joint & Musculoskeletal Health",
      gu: "સાંધા અને સ્નાયુ સ્વાસ્થ્ય પરામર્શ",
      hi: "जोड़ों एवं मांसपेशियों का स्वास्थ्य"
    },
    desc: {
      en: "Vata-pacifying Ayurvedic care for joint stiffness, knee discomfort, lower back pain, cervical stiffness, and mobility support.",
      gu: "વાયુજન્ય સાંધાના દુખાવા, સંધિવા, કમરનો દુખાવો, ગરદનની જકડન માટે શાસ્ત્રીય માર્ગદર્શન.",
      hi: "संधिशूल (गठिया), जोड़ों की अकड़न, कमर दर्द और सर्वाइकल हेतु वातशामक उपचार।"
    },
    idealFor: {
      en: "Knee stiffness, lower back pain, neck stiffness, mobility issues",
      gu: "ઘૂંટણનો દુખાવો, કમરનો દુખાવો, ગરદનની જકડન",
      hi: "घुटनों का दर्द, पीठ दर्द, गर्दन की अकड़न"
    }
  },
  {
    id: "women",
    icon: "heart",
    category: "Women's Health",
    image: "assets/botanical/svc-women-shatavari-aloe.webp?v=3",
    imagePos: "object-[50%_24%]",
    alt: "Empathetic female Ayurvedic doctor consulting with a woman patient across a wooden desk with pink lotus blossoms",
    title: {
      en: "Women’s Health Consultation",
      gu: "મહિલા સ્વાસ્થ્ય અને હોર્મોનલ કેર",
      hi: "महिला स्वास्थ्य एवं हार्मोनल संतुलन"
    },
    desc: {
      en: "Confidential, empathetic Ayurvedic guidance for menstrual regularity, hormonal balance, PCOD/PCOS lifestyle care, and post-natal recovery.",
      gu: "માસિકની અનિયમિતતા, હોર્મોનલ અસંતુલન, પીસીઓડી/પીસીઓએસ અને સ્ત્રી આરોગ્ય માટે ગોપનીય સારવાર.",
      hi: "मासिक धर्म की अनियमितता, हार्मोनल असंतुलन, पीसीओडी/पीसीओएस हेतु व्यक्तिगत परामर्श।"
    },
    idealFor: {
      en: "Irregular cycles, hormonal balance, PCOD lifestyle concerns",
      gu: "અનિયમિત માસિક, પીસીઓડી, શારીરિક નબળાઈ",
      hi: "अनियमित मासिक धर्म, पीसीओडी, हार्मोनल असंतुलन"
    }
  },
  {
    id: "digestive",
    icon: "apple",
    category: "Gut Health",
    image: "assets/botanical/svc-digestive-spices.webp?v=3",
    imagePos: "object-[50%_55%]",
    alt: "Hands gently soothing the stomach beside steaming golden ginger-turmeric herbal tea, fresh ginger slices, and mint leaves",
    title: {
      en: "Digestive Health Consultation",
      gu: "પાચન અને જઠર સ્વાસ્થ્ય પરામર્શ",
      hi: "पाचन एवं उदर स्वास्थ्य परामर्श"
    },
    desc: {
      en: "Root-cause Ayurvedic management of chronic acidity, GERD, bloating, IBS, constipation, and sluggish Agni through diet realignment and classical herbs.",
      gu: "એસિડિટી, ગેસ, અપચો, કબજિયાત અને આઈબીએસ જેવી પાચન સમસ્યાઓનું મૂળથી નિદાન અને આહાર સુધારણા.",
      hi: "अम्लपित्त (एसिडिटी), गैस, अपच, कब्ज और संग्रहणी (IBS) जैसी उदर समस्याओं का मूल समाधान।"
    },
    idealFor: {
      en: "Hyperacidity, bloating, chronic constipation, sluggish digestion",
      gu: "એસિડિટી, પેટ ફૂલવું, જૂની કબજિયાત, મંદાગ્નિ",
      hi: "अम्लपित्त, पेट फूलना, पुरानी कब्ज, अपच"
    }
  },
  {
    id: "hairfall",
    icon: "sparkles",
    category: "Hair & Scalp Care",
    image: "assets/botanical/svc-hairfall-bhringraj.webp?v=2",
    alt: "Close-up of thick dark hair gently parted while nourishing amber Bhringraj oil is massaged onto the scalp",
    title: {
      en: "Hair Fall, Hair Loss & Scalp Care",
      gu: "વાળ ખરવા અને ખોડો પરામર્શ",
      hi: "बाल झड़ना, रूसी एवं केश स्वास्थ्य"
    },
    desc: {
      en: "Targeted Pitta-Vata balancing for Khalitya (hair fall), Palitya (premature greying), and dandruff with classical Kesha Rasayana nutrition.",
      gu: "વાળ ખરવા, અકાળે સફેદ થવા અને ખોડાનું પિત્ત-વાત દોષ આધારિત મૂળથી નિદાન અને સારવાર.",
      hi: "खालित्य (बाल झड़ना), पालित्य और रूसी का पित्त-वात संतुलन द्वारा जड़ से आयुर्वेदिक उपचार।"
    },
    idealFor: {
      en: "Hair thinning, stubborn dandruff, scalp itchiness, stress-related hair fall",
      gu: "અતિશય વાળ ખરવા, ખોડો, વાળ પાતળા થવા",
      hi: "अत्यधिक बाल झड़ना, जिद्दी रूसी, सिर में खुजली"
    }
  }
];

const FAQS_DATA = [
  {
    q: {
      en: "How do I book an appointment with Dr. Apkesha Patel?",
      gu: "ડૉ. અપેક્ષા પટેલ સાથે એપોઇન્ટમેન્ટ કેવી રીતે બુક કરવી?",
      hi: "डॉ. अपेक्षा पटेल के साथ अपॉइंटमेंट कैसे बुक करें?"
    },
    a: {
      en: "Select Online Video Consultation (₹600) or In-Person Clinic Visit (₹500), choose your date and an open time slot, enter your details, and complete payment. You can also reach our clinic desk on WhatsApp at +91 83476 75394.",
      gu: "ઓનલાઇન વિડીયો પરામર્શ (₹૬૦૦) અથવા રૂબરૂ ક્લિનિક મુલાકાત (₹૫૦૦) પસંદ કરો, તારીખ અને ઉપલબ્ધ સમય સ્લોટ પસંદ કરી વિગતો ભરો અને પેમેન્ટ પૂર્ણ કરો.",
      hi: "ऑनलाइन वीडियो परामर्श (₹600) या प्रत्यक्ष क्लिनिक विजिट (₹500) चुनें, तिथि और उपलब्ध स्लॉट चुनकर विवरण भरें और भुगतान पूरा करें।"
    }
  },
  {
    q: {
      en: "Are online video consultations available outside Gujarat?",
      gu: "શું ગુજરાત બહારના દર્દીઓ માટે ઓનલાઇન પરામર્શ ઉપલબ્ધ છે?",
      hi: "क्या गुजरात के बाहर रहने वाले मरीजों के लिए ऑनलाइन परामर्श उपलब्ध है?"
    },
    a: {
      en: "Yes, online consultations are available across India and internationally via Google Meet or WhatsApp Video Call, followed by digital prescriptions and diet plans.",
      gu: "હા, Google Meet અથવા WhatsApp વિડીયો કોલ દ્વારા ભારત અને વિદેશના દર્દીઓ માટે ઓનલાઇન પરામર્શ ઉપલબ્ધ છે.",
      hi: "हाँ, Google Meet या WhatsApp वीडियो कॉल द्वारा भारत और विदेश के मरीजों के लिए ऑनलाइन परामर्श उपलब्ध है।"
    }
  },
  {
    q: {
      en: "Where is the in-person clinic located?",
      gu: "રૂબરૂ પરામર્શ માટે ક્લિનિક ક્યાં આવેલું છે?",
      hi: "प्रत्यक्ष परामर्श के लिए क्लिनिक कहाँ स्थित है?"
    },
    a: {
      en: "In-person consultations take place in Lunawada, Mahisagar, Gujarat 389230 during evening hours (Mon–Sat 5:00 PM – 8:30 PM) and Sunday mornings (9:30 AM – 1:00 PM) by prior appointment.",
      gu: "રૂબરૂ પરામર્શ લુણાવાડા, મહીસાગર, ગુજરાત - ૩૮૯૨૩૦ ખાતે સોમથી શનિ સાંજે ૫:૦૦ થી ૮:૩૦ અને રવિવારે સવારે ૯:૩૦ થી ૧:૦૦ દરમિયાન પૂર્વ એપોઇન્ટમેન્ટથી થાય છે.",
      hi: "प्रत्यक्ष परामर्श लूणावाडा, महीसागर, गुजरात - ३८९२३० में सोमवार से शनिवार शाम ५:०० से ८:३० और रविवार सुबह ९:३० से १:०० बजे तक पूर्व बुकिंग द्वारा होता है।"
    }
  },
  {
    q: {
      en: "What medical reports should I keep ready?",
      gu: "પરામર્શ પહેલાં કયા રિપોર્ટ તૈયાર રાખવા?",
      hi: "परामर्श से पहले कौन सी रिपोर्ट तैयार रखनी चाहिए?"
    },
    a: {
      en: "Please keep recent blood tests, ultrasound/MRI/X-ray reports, and a list of your current medications ready. You can share report photos via WhatsApp before your slot.",
      gu: "તાજેતરના બ્લડ રિપોર્ટ, સોનોગ્રાફી/એક્સ-રે અને હાલ ચાલુ દવાઓની યાદી તૈયાર રાખો. તમે રિપોર્ટ વોટ્સએપ પર પણ મોકલી શકો છો.",
      hi: "हाल की खून की जांच, सोनोग्राफी/एक्स-रे और चल रही दवाओं की सूची तैयार रखें। आप रिपोर्ट की फोटो व्हाट्सएप पर पहले भेज सकते हैं।"
    }
  },
  {
    q: {
      en: "What are the consultation fees and payment options?",
      gu: "પરામર્શ ફી અને પેમેન્ટના વિકલ્પો શું છે?",
      hi: "परामर्श शुल्क और भुगतान के विकल्प क्या हैं?"
    },
    a: {
      en: "Online Video Consultation is ₹600 and In-Person Clinic Consultation is ₹500. Online payments are processed securely via Razorpay (UPI, Cards, NetBanking, Wallets). In-person visits may also support paying at the clinic desk.",
      gu: "ઓનલાઇન વિડીયો પરામર્શ ફી ₹૬૦૦ અને રૂબરૂ ક્લિનિક ફી ₹૫૦૦ છે. ઓનલાઇન પેમેન્ટ Razorpay દ્વારા સુરક્ષિત રીતે થાય છે.",
      hi: "ऑनलाइन वीडियो परामर्श शुल्क ₹६०० और प्रत्यक्ष क्लिनिक शुल्क ₹५०० है। ऑनलाइन भुगतान Razorpay द्वारा सुरक्षित रूप से किया जाता है।"
    }
  },
  {
    q: {
      en: "How do I reschedule or cancel an appointment?",
      gu: "એપોઇન્ટમેન્ટ રદ કરવા કે સમય બદલવા શું કરવું?",
      hi: "अपॉइंटमेंट रद्द करने या समय बदलने के लिए क्या करें?"
    },
    a: {
      en: "Message our clinic desk on WhatsApp at +91 83476 75394 at least 3 hours prior to your scheduled time and we will help reschedule your slot.",
      gu: "તમારા નિર્ધારિત સમયના ઓછામાં ઓછા ૩ કલાક પહેલાં +૯૧ ૮૩૪૭૬ ૭૫૩૯૪ પર વોટ્સએપ કરો.",
      hi: "निर्धारित समय से कम से कम ३ घंटे पहले +९१ ८३४७६ ७५३९४ पर व्हाट्सएप संदेश भेजें।"
    }
  },
  {
    q: {
      en: "Which languages are supported during consultation?",
      gu: "પરામર્શ કઈ ભાષાઓમાં ઉપલબ્ધ છે?",
      hi: "परामर्श किन भाषाओं में उपलब्ध है?"
    },
    a: {
      en: "Dr. Apkesha conducts consultations fluently in Gujarati (ગુજરાતી), Hindi (हिन्दी), and English.",
      gu: "ડૉ. અપેક્ષા ગુજરાતી, હિન્દી અને અંગ્રેજી ત્રણેય ભાષાઓમાં પરામર્શ આપે છે.",
      hi: "डॉ. अपेक्षा गुजराती, हिन्दी और अंग्रेजी तीनों भाषाओं में परामर्श देती हैं।"
    }
  }
];

const CERTIFICATES_DATA = [
  {
    id: "cert-bams",
    badge: { en: "Primary Degree", gu: "મુખ્ય પદવી", hi: "प्रमुख उपाधि" },
    title: {
      en: "BAMS Degree — Bachelor of Ayurvedic Medicine & Surgery",
      gu: "BAMS પદવી — બેચલર ઓફ આયુર્વેદિક મેડિસિન એન્ડ સર્જરી",
      hi: "BAMS उपाधि — बैचलर ऑफ आयुर्वेदिक मेडिसिन एंड सर्जरी"
    },
    issuer: {
      en: "Recognised Medical University, Gujarat (Institution & Year Placeholder)",
      gu: "માન્ય મેડિકલ યુનિવર્સિટી, ગુજરાત (સંસ્થા અને વર્ષ અપડેટ માટે)",
      hi: "मान्यता प्राप्त चिकित्सा विश्वविद्यालय, गुजरात (संस्थान व वर्ष प्लेसहोल्डर)"
    },
    date: { en: "Status: Verified Degree • Document Scan Placeholder", gu: "સ્થિતિ: માન્ય ડિગ્રી • સ્કેન કોપી બાકી", hi: "स्थिति: सत्यापित डिग्री • दस्तावेज़ प्रतीक्षित" },
    icon: "graduation-cap",
    note: {
      en: "Formal 5.5-year medical qualification including clinical internship. Official degree scan can be uploaded here when supplied.",
      gu: "ક્લિનિકલ ઇન્ટર્નશિપ સહિતની ૫.૫ વર્ષની તબીબી પદવી. સત્તાવાર પ્રમાણપત્રની નકલ અહીં ઉમેરી શકાય છે.",
      hi: "क्लिनिकल इंटर्नशिप सहित ५.५ वर्ष की चिकित्सा उपाधि। आधिकारिक प्रमाणपत्र की प्रति यहाँ अपलोड की जा सकती है।"
    }
  },
  {
    id: "cert-phc",
    badge: { en: "Public Health Service", gu: "જાહેર આરોગ્ય સેવા", hi: "जन स्वास्थ्य सेवा" },
    title: {
      en: "AYUSH Medical Officer Experience Record",
      gu: "આયુષ મેડિકલ ઓફિસર સેવા અનુભવ",
      hi: "आयुष मेडिकल ऑफिसर सेवा अनुभव"
    },
    issuer: {
      en: "Government Primary Health Centre (PHC), Gujarat",
      gu: "સરકારી પ્રાથમિક આરોગ્ય કેન્દ્ર (PHC), ગુજરાત",
      hi: "सरकारी प्राथमिक स्वास्थ्य केंद्र (PHC), गुजरात"
    },
    date: { en: "4+ Years Healthcare Experience", gu: "૪+ વર્ષનો આરોગ્ય સેવા અનુભવ", hi: "४+ वर्षों का स्वास्थ्य सेवा अनुभव" },
    icon: "building-2",
    note: {
      en: "Clinical public healthcare service managing primary Ayurvedic consultations, community wellness, and chronic care at Govt. PHC, Gujarat.",
      gu: "ગુજરાતના સરકારી પ્રાથમિક આરોગ્ય કેન્દ્ર ખાતે આયુષ મેડિકલ ઓફિસર તરીકેની તબીબી સેવાનો અનુભવ.",
      hi: "गुजरात के सरकारी प्राथमिक स्वास्थ्य केंद्र में आयुष मेडिकल ऑफिसर के रूप में क्लिनिकल सेवा का अनुभव।"
    }
  },
  {
    id: "cert-reg",
    badge: { en: "Medical Registration", gu: "તબીબી નોંધણી", hi: "चिकित्सा पंजीकरण" },
    title: {
      en: "Ayurvedic Medical Council Registration",
      gu: "ગુજરાત આયુર્વેદિક બોર્ડ નોંધણી",
      hi: "आयुर्वेदिक मेडिकल काउंसिल पंजीकरण"
    },
    issuer: {
      en: "Gujarat Board of Ayurvedic & Unani Systems of Medicine",
      gu: "ગુજરાત બોર્ડ ઓફ આયુર્વેદિક એન્ડ યુનાની સિસ્ટમ્સ ઓફ મેડિસિન",
      hi: "गुजरात बोर्ड ऑफ आयुर्वेदिक एंड यूनानी सिस्टम्स ऑफ मेडिसिन"
    },
    date: { en: "Registration Record Available at Clinic Desk", gu: "નોંધણી વિગત ક્લિનિક ડેસ્ક પર ઉપલબ્ધ", hi: "पंजीकरण विवरण क्लिनिक डेस्क पर उपलब्ध" },
    icon: "shield-check",
    note: {
      en: "Registration certificate preview placeholder. Verified registration number and certificate image will appear here once provided by Dr. Apkesha Patel.",
      gu: "ચકાસાયેલ રજીસ્ટ્રેશન નંબર અને પ્રમાણપત્રની છબી ડૉ. અપેક્ષા પટેલ દ્વારા પ્રાપ્ત થયે અહીં ઉમેરવામાં આવશે.",
      hi: "सत्यापित पंजीकरण संख्या और प्रमाणपत्र की छवि डॉ. अपेक्षा पटेल द्वारा प्रदान किए जाने पर यहाँ प्रदर्शित की जाएगी।"
    }
  }
];

let approvedTestimonials = [];

let doctorData = { ...DEFAULT_DOCTOR_DATA };
let currentLang = 'en';
let appointments = [];
const pageCache = new Map();
let isNavigating = false;

document.addEventListener('DOMContentLoaded', () => {
  initLanguage();
  loadDoctorData();
  loadAppointments();
  initCurrentPage();
  initSeamlessNavigation();
  initLangDropdownGlobalClose();
  initBackToTopButton();
  initStickyHeaderDepth();
  initModalEscapeClose();
});

function initCurrentPage() {
  renderDynamicDoctorData();
  renderServices();
  renderCertifications();
  renderTestimonials();
  loadApprovedTestimonials();
  loadHeroNextSlotBadge();
  renderFaqs();
  initDateInput();
  initLucideIcons();
  setupEventListeners();
  applyBookingQueryParams();
  applyLanguage(currentLang);
  initClinicalTools();
  updateNavActiveState();
  initScrollReveals();
  initStickyMobileCta();
  initStatCountUps();
  initWhyConsultInteractive();
  updateLiveBookingPreview();
}

// ============================================================
// SEAMLESS NAVIGATION
// ============================================================
function initSeamlessNavigation() {
  pageCache.set(getNormalizedPath(window.location.href), document.documentElement.outerHTML);
  document.addEventListener('click', handleLinkClick);
  document.addEventListener('mouseover', handleLinkPrefetch);
  window.addEventListener('popstate', () => {
    performPageSwap(window.location.href, window.location.hash, false);
  });
}

function toCleanRoutePath(pathname) {
  let p = pathname || '/';
  if (p === '/index.html' || p === '/index') return '/';
  if (p.toLowerCase().endsWith('.html')) p = p.slice(0, -5) || '/';
  if (p.length > 1 && p.endsWith('/')) p = p.slice(0, -1);
  return p;
}

function getNormalizedPath(urlStr) {
  try {
    const u = new URL(urlStr, window.location.href);
    return u.origin + toCleanRoutePath(u.pathname);
  } catch (e) {
    return urlStr;
  }
}

function isInternalLink(a) {
  if (!a || !a.href) return false;
  if (a.target === '_blank' || a.hasAttribute('download')) return false;
  const href = a.getAttribute('href') || '';
  if (href.startsWith('mailto:') || href.startsWith('tel:') || href.startsWith('javascript:') || href.includes('wa.me')) return false;
  if (href.startsWith('/admin') || href.startsWith('/api')) return false;
  try {
    const linkUrl = new URL(a.href, window.location.href);
    return linkUrl.origin === window.location.origin;
  } catch (e) {
    return false;
  }
}

function handleLinkClick(e) {
  const link = e.target.closest('a');
  if (!link || !isInternalLink(link)) return;
  const currentUrl = new URL(window.location.href);
  const targetUrl = new URL(link.href, window.location.href);

  if (targetUrl.pathname === currentUrl.pathname && targetUrl.hash) {
    e.preventDefault();
    const targetEl = document.querySelector(targetUrl.hash);
    if (targetEl) {
      targetEl.classList.add('is-visible');
      if (typeof link.blur === 'function') link.blur();
      history.pushState(null, '', targetUrl.hash);
      const headerHeight = document.querySelector('header')?.offsetHeight || 65;
      const targetTop = Math.max(0, targetEl.getBoundingClientRect().top + window.scrollY - headerHeight);
      window.scrollTo({ top: targetTop, behavior: 'smooth' });
    }
    document.getElementById('mobileMenuDrawer')?.classList.add('hidden');
    return;
  }
  if (targetUrl.pathname === currentUrl.pathname && !targetUrl.hash) {
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: 'smooth' });
    document.getElementById('mobileMenuDrawer')?.classList.add('hidden');
    return;
  }
  if (window.location.protocol === 'file:') return;
  e.preventDefault();
  performPageSwap(link.href, targetUrl.hash, true);
}

function handleLinkPrefetch(e) {
  const link = e.target.closest('a');
  if (!link || !isInternalLink(link) || window.location.protocol === 'file:') return;
  const targetUrl = new URL(link.href, window.location.href);
  if (targetUrl.pathname === window.location.pathname) return;
  const normPath = getNormalizedPath(link.href);
  if (!pageCache.has(normPath)) {
    fetch(link.href, { credentials: 'same-origin' })
      .then(res => res.ok ? res.text() : null)
      .then(html => { if (html) pageCache.set(normPath, html); })
      .catch(() => {});
  }
}

async function performPageSwap(urlStr, hash = '', pushState = true) {
  if (isNavigating) return;
  isNavigating = true;
  const progressBar = document.getElementById('pageProgressBar');
  const pageContainer = document.getElementById('pageContent');
  if (progressBar) { progressBar.classList.add('active'); progressBar.style.width = '40%'; }
  if (pageContainer) pageContainer.classList.add('page-leaving');
  document.getElementById('mobileMenuDrawer')?.classList.add('hidden');

  const normPath = getNormalizedPath(urlStr);
  const cleanDisplayUrl = (() => {
    try {
      const u = new URL(urlStr, window.location.href);
      return toCleanRoutePath(u.pathname) + (u.search || '') + (hash || u.hash || '');
    } catch (e) {
      return urlStr;
    }
  })();
  try {
    let htmlText = pageCache.get(normPath);
    if (!htmlText) {
      const res = await fetch(urlStr, { credentials: 'same-origin' });
      if (!res.ok) throw new Error('Page fetch failed');
      htmlText = await res.text();
      pageCache.set(normPath, htmlText);
    }
    await new Promise(r => setTimeout(r, 100));
    const parser = new DOMParser();
    const doc = parser.parseFromString(htmlText, 'text/html');
    const newPageContent = doc.getElementById('pageContent') || doc.querySelector('main');
    if (!newPageContent) { window.location.href = cleanDisplayUrl; return; }
    if (doc.title) document.title = doc.title;
    if (pageContainer) {
      pageContainer.innerHTML = newPageContent.innerHTML;
      pageContainer.className = 'page-transition-content min-h-[60vh] page-entering';
    }
    if (pushState) history.pushState({ path: cleanDisplayUrl }, '', cleanDisplayUrl);
    if (hash && document.querySelector(hash)) {
      document.querySelector(hash).scrollIntoView({ behavior: 'smooth' });
    } else {
      window.scrollTo({ top: 0, behavior: 'instant' });
    }
    updateNavActiveState(cleanDisplayUrl);
    initCurrentPage();
    requestAnimationFrame(() => {
      pageContainer?.classList.remove('page-entering', 'page-leaving');
    });
    if (progressBar) {
      progressBar.style.width = '100%';
      setTimeout(() => { progressBar.classList.remove('active'); progressBar.style.width = '0%'; }, 220);
    }
  } catch (err) {
    window.location.href = cleanDisplayUrl;
  } finally {
    isNavigating = false;
  }
}

function updateNavActiveState(targetUrlStr) {
  let targetPath = '/';
  try {
    targetPath = toCleanRoutePath(new URL(targetUrlStr || window.location.href, window.location.href).pathname);
  } catch (e) {}
  document.querySelectorAll('nav a, #mobileMenuDrawer a').forEach(a => {
    const rawAttr = a.getAttribute('href') || '';
    if (rawAttr.includes('#')) {
      a.classList.remove('active');
      return;
    }
    const rawHref = rawAttr.split('#')[0];
    let aClean = '/';
    try {
      aClean = toCleanRoutePath(new URL(rawHref || '/', window.location.origin).pathname);
    } catch (e) {}
    a.classList.toggle('active', aClean === targetPath);
  });
}

// ============================================================
// MULTILINGUAL ENGINE
// ============================================================
function initLanguage() {
  const savedLang = localStorage.getItem('ayur_lang');
  currentLang = (savedLang === 'en' || savedLang === 'gu' || savedLang === 'hi') ? savedLang : 'en';
}

function setLanguage(lang) {
  if (lang !== 'en' && lang !== 'gu' && lang !== 'hi') return;
  currentLang = lang;
  localStorage.setItem('ayur_lang', lang);
  applyLanguage(currentLang);
  renderServices();
  renderCertifications();
  renderTestimonials();
  loadHeroNextSlotBadge();
  renderFaqs();
  initClinicalTools();
  updateBookingFeeLabel();
  updateTimeSlotsUI();
  initLucideIcons();
  closeLangDropdown();
}

function toggleLangDropdown(btn) {
  const wrapper = btn ? btn.closest('.lang-dropdown-wrapper') : null;
  const menu = wrapper ? wrapper.querySelector('.lang-dropdown-menu') : null;
  if (!menu) return;
  const wasHidden = menu.classList.contains('hidden');
  closeLangDropdown();
  if (wasHidden) {
    menu.classList.remove('hidden');
    btn.setAttribute('aria-expanded', 'true');
  }
}

function closeLangDropdown() {
  document.querySelectorAll('.lang-dropdown-menu').forEach(menu => menu.classList.add('hidden'));
  document.querySelectorAll('.lang-dropdown-trigger').forEach(tr => tr.setAttribute('aria-expanded', 'false'));
}

function initLangDropdownGlobalClose() {
  if (window._langDropdownBound) return;
  window._langDropdownBound = true;
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.lang-dropdown-wrapper')) {
      closeLangDropdown();
    }
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeLangDropdown();
      closeCertificateModal();
    }
  });
}

const LOCALIZED_DIGITS = {
  gu: ['૦', '૧', '૨', '૩', '૪', '૫', '૬', '૭', '૮', '૯'],
  hi: ['०', '१', '२', '३', '४', '५', '६', '७', '८', '९'],
};

function formatLocalizedDigits(value, lang = currentLang) {
  const map = LOCALIZED_DIGITS[lang];
  if (!map) return String(value ?? '');
  return String(value ?? '').replace(/\d/g, d => map[Number(d)]);
}

function updateLocalizedPhoneNumbers(lang = currentLang) {
  const displayPhone = formatLocalizedDigits(doctorData.phone, lang);
  document.querySelectorAll('.doc-phone').forEach(el => {
    el.textContent = displayPhone;
  });
}

function t(key, fallback = '') {
  return (I18N[currentLang] && I18N[currentLang][key]) || (I18N.en && I18N.en[key]) || fallback;
}

function applyLanguage(lang) {
  const dict = I18N[lang] || I18N.en;
  document.documentElement.lang = lang;

  const langLabels = { en: 'English', gu: 'ગુજરાતી', hi: 'हिन्दी' };
  document.querySelectorAll('.lang-current-label').forEach(el => {
    el.textContent = langLabels[lang] || 'English';
  });

  document.querySelectorAll('.lang-option-btn').forEach(btn => {
    const isActive = btn.getAttribute('data-lang') === lang;
    btn.classList.toggle('is-active-lang', isActive);
    btn.setAttribute('aria-selected', isActive ? 'true' : 'false');
    const check = btn.querySelector('.lang-check-icon');
    if (check) check.classList.toggle('opacity-0', !isActive);
  });

  document.querySelectorAll('.lang-btn').forEach(btn => {
    const isActive = btn.getAttribute('data-lang') === lang;
    btn.className = isActive
      ? 'lang-btn px-2.5 py-0.5 rounded-full transition-all text-sm font-bold bg-white text-[#164E3B] shadow-xs whitespace-nowrap'
      : 'lang-btn px-2.5 py-0.5 rounded-full transition-all text-sm font-medium text-stone-100 hover:text-white bg-transparent whitespace-nowrap';
  });

  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (dict[key]) el.textContent = dict[key];
  });

  document.querySelectorAll('[data-i18n-ph]').forEach(el => {
    const key = el.getAttribute('data-i18n-ph');
    if (dict[key]) el.placeholder = dict[key];
  });

  updateLocalizedPhoneNumbers(lang);
  if (typeof renderWhySpotlight === 'function' && document.getElementById('whySpotlightCard')) {
    renderWhySpotlight(window._activeWhyIndex || 0, false);
  }
}

// ============================================================
// DOCTOR DATA SYNC
// ============================================================
function loadDoctorData() {
  doctorData = { ...DEFAULT_DOCTOR_DATA };
  fetch('/api/doctor-info')
    .then(res => res.ok ? res.json() : null)
    .then(data => {
      if (data && data.success && data.doctor) {
        if (data.doctor.online_fee) doctorData.onlineFee = parseFloat(data.doctor.online_fee);
        if (data.doctor.in_clinic_fee) doctorData.inClinicFee = parseFloat(data.doctor.in_clinic_fee);
        if (data.doctor.phone) doctorData.phone = data.doctor.phone;
        if (data.doctor.whatsapp) doctorData.whatsapp = data.doctor.whatsapp;
        if (data.doctor.email) doctorData.email = data.doctor.email;
        if (data.doctor.clinic_address) doctorData.address = data.doctor.clinic_address;
        if (data.doctor.booking_window_days) doctorData.bookingWindowDays = parseInt(data.doctor.booking_window_days, 10) || 14;
        doctorData.razorpayConfigured = !!data.doctor.razorpay_configured;
        doctorData.paymentPolicy = data.doctor.payment_policy || 'required_all';
        renderDynamicDoctorData();
        updateBookingFeeLabel();
        initDateInput();
      }
    })
    .catch(() => {});
}

function renderDynamicDoctorData() {
  document.querySelectorAll('.doc-name').forEach(el => el.textContent = doctorData.name);
  document.querySelectorAll('.doc-degree').forEach(el => el.textContent = doctorData.degree);
  document.querySelectorAll('.doc-address').forEach(el => el.textContent = doctorData.address);
  updateLocalizedPhoneNumbers(currentLang);
  document.querySelectorAll('.doc-email').forEach(el => el.textContent = doctorData.email);
  document.querySelectorAll('.doc-inclinic-fee').forEach(el => el.textContent = `₹${doctorData.inClinicFee}`);
  document.querySelectorAll('.doc-online-fee').forEach(el => el.textContent = `₹${doctorData.onlineFee}`);

  const telHref = `tel:${doctorData.phone.replace(/[^+\d]/g, '')}`;
  const waHref = `https://wa.me/${doctorData.whatsapp}`;
  const mailHref = `mailto:${doctorData.email}`;
  document.querySelectorAll('.doc-phone-link').forEach(el => el.setAttribute('href', telHref));
  document.querySelectorAll('.doc-whatsapp-link').forEach(el => el.setAttribute('href', waHref));
  document.querySelectorAll('.doc-email-link').forEach(el => el.setAttribute('href', mailHref));
}

// ============================================================
// SERVICES & FAQS
// ============================================================
function renderServices() {
  const container = document.getElementById('servicesGrid');
  if (!container) return;

  if (container.dataset.layout === 'hex') {
    container.innerHTML = SERVICES_DATA.map(s => {
      const title = s.title[currentLang] || s.title.en;
      return `
        <button type="button" onclick="selectServiceForBooking('${s.id}')" class="service-hex-wrap group w-full text-center focus:outline-none">
          <div class="service-hex-outer">
            <div class="service-hex-inner">
              <div class="h-[46%] sm:h-[50%] w-full overflow-hidden bg-[#E7EFE7]">
                <img src="${escapeHtml(s.image)}" alt="${escapeHtml(s.alt)}" width="720" height="405" loading="lazy" class="botanical-card-img w-full h-full object-cover ${escapeHtml(s.imagePos || 'object-center')}">
              </div>
              <div class="h-[54%] sm:h-[50%] px-2.5 sm:px-3.5 pt-2 pb-5 flex flex-col items-center justify-center bg-white">
                <h3 class="text-[11.5px] sm:text-[13.5px] font-bold text-[#1B3A2C] group-hover:text-[#C85A0A] leading-[1.22] transition-colors">${escapeHtml(title)}</h3>
                <span class="mt-1 text-[10.5px] sm:text-[11.5px] font-semibold text-forest/85 group-hover:text-forest inline-flex items-center gap-1">
                  <span>${escapeHtml(t('btnCardBook', 'Book Now'))}</span>
                  <i data-lucide="arrow-right" class="w-3 h-3"></i>
                </span>
              </div>
            </div>
          </div>
        </button>
      `;
    }).join('');
    initLucideIcons();
    return;
  }

  container.innerHTML = SERVICES_DATA.map(s => {
    const title = s.title[currentLang] || s.title.en;
    const desc = s.desc[currentLang] || s.desc.en;
    const idealFor = s.idealFor[currentLang] || s.idealFor.en;
    const btnText = t('btnCardBook', 'Book Now');

    return `
      <div class="group bg-white rounded-2xl overflow-hidden border border-[#164E3B]/10 shadow-luxury-sm card-hover-lift flex flex-col justify-between h-full">
        <div class="h-36 w-full overflow-hidden bg-[#E7EFE7] border-b border-[#EAE3D3]">
          <img src="${escapeHtml(s.image)}" alt="${escapeHtml(s.alt)}" width="720" height="405" loading="lazy" class="botanical-card-img w-full h-full object-cover ${escapeHtml(s.imagePos || 'object-center')}">
        </div>
        <div class="p-4 flex-1 flex flex-col justify-between space-y-2.5">
          <div class="flex-1 flex flex-col space-y-2">
            <div class="flex items-center justify-between gap-2">
              <div class="w-8 h-8 rounded-lg bg-[#E7EFE7] text-[#164E3B] flex items-center justify-center flex-shrink-0">
                <i data-lucide="${s.icon}" class="w-4 h-4"></i>
              </div>
              <span class="text-[13px] font-semibold px-2.5 py-0.5 rounded-full bg-[#FAF8F2] text-[#164E3B] border border-[#EAE3D3]">
                ${escapeHtml(s.category)}
              </span>
            </div>
            <div>
              <h3 class="text-lg font-semibold text-[#26312B] leading-snug">${escapeHtml(title)}</h3>
              <p class="text-sm text-[#36443D] leading-[1.5] mt-1 line-clamp-3">${escapeHtml(desc)}</p>
            </div>
            <div class="mt-auto px-3 py-1.5 rounded-xl bg-[#FAF8F2] border border-[#EAE3D3] text-[13px] leading-snug text-[#26312B]">
              <div class="line-clamp-2">
                <strong class="font-semibold text-[#164E3B]">${currentLang === 'gu' ? 'મુખ્ય લક્ષણો:' : (currentLang === 'hi' ? 'प्रमुख लक्षण:' : 'Indications:')}</strong>
                <span class="text-[#36443D]"> ${escapeHtml(idealFor)}</span>
              </div>
            </div>
          </div>
          <div class="pt-2.5 border-t border-stone-200 flex items-center justify-between gap-2">
            <span class="text-[13px] font-medium text-[#3F4D46] whitespace-nowrap">
              ${currentLang === 'gu' ? 'ઓનલાઇન / રૂબરૂ' : (currentLang === 'hi' ? 'ऑनलाइन / प्रत्यक्ष' : 'Online / In-Person')}
            </span>
            <button onclick="selectServiceForBooking('${s.id}')" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[#C85A0A] hover:bg-[#A94708] text-white font-semibold text-sm transition-colors shadow-xs whitespace-nowrap flex-shrink-0">
              <span>${escapeHtml(btnText)}</span>
              <i data-lucide="arrow-right" class="w-3.5 h-3.5 flex-shrink-0"></i>
            </button>
          </div>
        </div>
      </div>
    `;
  }).join('');
  initLucideIcons();
}

function renderCertifications() {
  const container = document.getElementById('certificationsGrid');
  if (!container) return;

  const btnText = t('certViewBtn', 'View Certificate');
  container.innerHTML = CERTIFICATES_DATA.map(c => {
    const badge = c.badge[currentLang] || c.badge.en;
    const title = c.title[currentLang] || c.title.en;
    const issuer = c.issuer[currentLang] || c.issuer.en;
    const date = c.date[currentLang] || c.date.en;

    return `
      <article class="bg-white rounded-2xl p-4 sm:p-5 border border-[#EAE3D3] shadow-luxury-sm card-hover-lift flex flex-col justify-between space-y-3">
        <div class="space-y-3">
          <div class="flex items-center justify-between gap-2">
            <div class="w-10 h-10 rounded-xl bg-[#E7EFE7] text-[#164E3B] border border-[#A5B99A]/50 flex items-center justify-center flex-shrink-0">
              <i data-lucide="${c.icon}" class="w-5 h-5"></i>
            </div>
            <span class="text-[13px] font-semibold px-2.5 py-0.5 rounded-full bg-[#FFF3E7] text-[#C85A0A] border border-[#E8B58B]">
              ${escapeHtml(badge)}
            </span>
          </div>
          <div class="px-3 py-2.5 rounded-xl bg-[#FAF8F2] border border-dashed border-[#B89B62]/60 flex items-center gap-2.5">
            <i data-lucide="file-badge-2" class="w-5 h-5 text-[#164E3B] flex-shrink-0"></i>
            <p class="text-[13px] font-medium text-[#3F4D46] leading-snug">${escapeHtml(date)}</p>
          </div>
          <div class="space-y-1">
            <h3 class="text-lg font-semibold text-[#26312B] leading-snug">${escapeHtml(title)}</h3>
            <p class="text-sm font-medium text-[#164E3B]">${escapeHtml(issuer)}</p>
          </div>
        </div>
        <div class="pt-3 border-t border-[#EAE3D3]">
          <button type="button" onclick="openCertificateModal('${c.id}')"
            class="w-full py-2 px-4 rounded-xl border border-[#164E3B] text-[#164E3B] hover:bg-[#164E3B] hover:text-white font-semibold text-sm transition-colors flex items-center justify-center gap-2">
            <i data-lucide="eye" class="w-4 h-4"></i>
            <span>${escapeHtml(btnText)}</span>
          </button>
        </div>
      </article>
    `;
  }).join('');
  initLucideIcons();
}

async function loadApprovedTestimonials() {
  const container = document.getElementById('testimonialsGrid');
  if (!container) return;
  try {
    const res = await fetch(`/api/testimonials?t=${Date.now()}`, { cache: 'no-store' });
    const data = await res.json();
    if (res.ok && data.success && Array.isArray(data.testimonials)) {
      approvedTestimonials = data.testimonials;
      renderTestimonials();
    }
  } catch (err) {
    console.warn('Could not load patient testimonials:', err);
  }
}

function getInitialsFromName(name) {
  const parts = String(name || 'Patient').trim().split(/\s+/).filter(Boolean);
  if (parts.length === 0) return 'PT';
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
}

const BANNED_FEEDBACK_TERMS = [
  'fuck', 'fucking', 'fucker', 'fucked', 'shit', 'bullshit', 'bitch',
  'asshole', 'bastard', 'cunt', 'dick', 'pussy', 'whore', 'slut',
  'motherfucker', 'dumbass', 'idiot', 'moron',
  'madarchod', 'bhenchod', 'behenchod', 'bhosdike', 'bhosdi',
  'chutiya', 'chutiye', 'gandu', 'gaand', 'harami', 'haramkhor',
  'kamina', 'kamine', 'randi', 'chinal', 'loda', 'lauda', 'lodo',
  'bhadvo', 'chodu', 'ભડવો', 'માદરચોદ', 'ચૂતિયા', 'રાંડ',
  'मादरचोद', 'बहनचोद', 'चूतिया', 'भोसड़ी', 'हरामी', 'रंडी',
  'porn', 'xxx', 'escort', 'viagra', 'casino', 'betting', 'crypto', 'bitcoin'
];

function containsBannedFeedbackWords(text) {
  const raw = String(text || '').trim();
  if (!raw) return false;
  if (/(https?:\/\/|www\.|t\.me\/|\.[a-z]{2,4}\/)/i.test(raw)) return true;
  const lowered = raw.toLowerCase();
  const deobfuscated = lowered
    .replace(/@/g, 'a').replace(/\$/g, 's').replace(/!/g, 'i')
    .replace(/0/g, 'o').replace(/1/g, 'i').replace(/3/g, 'e');
  for (const cand of [lowered, deobfuscated]) {
    const collapsed = cand.replace(/([a-z])[*_.\-]+(?=[a-z])/g, '$1');
    for (const sample of [cand, collapsed]) {
      for (const term of BANNED_FEEDBACK_TERMS) {
        if (/^[a-z0-9]+$/.test(term)) {
          const escaped = term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
          if (new RegExp(`(^|[^a-z0-9])${escaped}($|[^a-z0-9])`).test(sample)) return true;
        } else if (sample.includes(term)) {
          return true;
        }
      }
    }
  }
  return false;
}

function renderTestimonials() {
  const container = document.getElementById('testimonialsGrid');
  if (!container) return;

  const visibleTestimonials = (approvedTestimonials || []).filter(item => !containsBannedFeedbackWords(item.message));
  if (visibleTestimonials.length === 0) {
    container.innerHTML = '';
    container.classList.add('hidden');
    return;
  }

  container.classList.remove('hidden');
  const dict = I18N[currentLang] || I18N.en;

  container.innerHTML = visibleTestimonials.map(item => {
    const starsCount = item.rating ? Math.min(5, Math.max(1, Number(item.rating))) : 0;
    const starsHtml = starsCount > 0
      ? `<div class="inline-flex items-center gap-0.5 text-[#C85A0A]" aria-label="${starsCount} out of 5 stars">${'★'.repeat(starsCount)}${'<span class="text-stone-300">★</span>'.repeat(5 - starsCount)}</div>`
      : '';
    const rawDate = String(item.approved_at || item.created_at || '').slice(0, 10);
    const verifiedLbl = currentLang === 'gu' ? 'ચકાસાયેલ દર્દી' : (currentLang === 'hi' ? 'सत्यापित रोगी' : 'Verified Patient');
    const showPublicName = Boolean(Number(item.show_name) === 1 && item.display_name && String(item.display_name).trim());
    const displayAuthor = showPublicName ? String(item.display_name).trim() : verifiedLbl;
    const avatarHtml = showPublicName
      ? `<span class="text-xs font-bold tracking-wide text-white">${escapeHtml(getInitialsFromName(displayAuthor))}</span>`
      : `<i data-lucide="user-check" class="w-4 h-4 text-white"></i>`;

    return `
      <article class="bg-white rounded-2xl p-4 sm:p-5 border border-[#EAE3D3] shadow-luxury-sm card-hover-lift flex flex-col justify-between space-y-3">
        <div class="space-y-2.5">
          <div class="flex items-center justify-between gap-2 flex-wrap">
            <span class="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-full bg-[#E7EFE7] text-[#164E3B] border border-[#A5B99A]/60 text-[13px] font-semibold">
              <i data-lucide="badge-check" class="w-3.5 h-3.5"></i>
              <span>${escapeHtml(item.consultation_type || 'Consultation')}</span>
            </span>
            ${starsHtml}
          </div>
          <p class="text-[15px] text-[#26312B] leading-snug">“${escapeHtml(item.message || '')}”</p>
        </div>
        <div class="pt-3 border-t border-[#EAE3D3] flex items-center justify-between gap-3">
          <div class="flex items-center gap-3 min-w-0">
            <div class="w-9 h-9 rounded-full bg-[#164E3B] text-white flex items-center justify-center flex-shrink-0 border border-white/40">
              ${avatarHtml}
            </div>
            <div class="min-w-0">
              <div class="text-sm font-semibold text-[#26312B] truncate">${escapeHtml(displayAuthor)}</div>
              <div class="text-[13px] text-[#3F4D46] truncate">${escapeHtml(item.health_focus || 'Ayurvedic Consultation')}</div>
            </div>
          </div>
          ${rawDate ? `<span class="text-[12px] text-[#3F4D46] whitespace-nowrap flex-shrink-0 tabular-nums">${escapeHtml(rawDate)}</span>` : ''}
        </div>
      </article>
    `;
  }).join('');
  initLucideIcons();
}

let selectedFeedbackRating = 0;

function ensureFeedbackModal() {
  let modal = document.getElementById('patientFeedbackModal');
  if (modal) return modal;

  modal = document.createElement('div');
  modal.id = 'patientFeedbackModal';
  modal.className = 'hidden fixed inset-0 z-50 overflow-y-auto bg-stone-900/60 backdrop-blur-xs flex items-center justify-center p-4';
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');

  modal.innerHTML = `
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 sm:p-7 shadow-2xl border border-[#EAE3D3] space-y-4 relative my-6">
      <div class="flex items-start justify-between gap-3 pb-3 border-b border-[#EAE3D3]">
        <div>
          <h3 id="fbModalTitle" class="text-xl font-bold text-[#26312B]">Share Your Patient Feedback</h3>
          <p id="fbModalSub" class="text-xs sm:text-[13px] text-[#3F4D46] mt-1 leading-relaxed">
            Your real experience helps other families make informed care decisions. Reviews appear on the website after Dr. Apkesha Patel verifies consent.
          </p>
        </div>
        <button type="button" onclick="closeFeedbackModal()" class="text-[#36443D] hover:text-[#26312B] p-1 flex-shrink-0" aria-label="Close feedback form">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>

      <form id="patientFeedbackForm" class="space-y-3.5" novalidate>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label for="fbPatientName" id="fbNameLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Your Name or Initials *</label>
            <input type="text" id="fbPatientName" required maxlength="80" placeholder="e.g. Rakesh Patel or R. P."
              class="w-full px-3.5 py-2.5 rounded-xl border border-[#EAE3D3] bg-[#FAF8F2] text-sm focus:outline-none focus:ring-2 focus:ring-[#164E3B]">
          </div>
          <div>
            <label for="fbPatientPhone" id="fbPhoneLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Registered Mobile (Optional, kept private)</label>
            <input type="tel" id="fbPatientPhone" maxlength="15" placeholder="10-digit mobile (optional)"
              class="w-full px-3.5 py-2.5 rounded-xl border border-[#EAE3D3] bg-[#FAF8F2] text-sm focus:outline-none focus:ring-2 focus:ring-[#164E3B]">
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <div>
            <label for="fbConsultationType" id="fbModeLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Consultation Type *</label>
            <select id="fbConsultationType" class="w-full px-3.5 py-2.5 rounded-xl border border-[#EAE3D3] bg-[#FAF8F2] text-sm focus:outline-none focus:ring-2 focus:ring-[#164E3B]">
              <option value="Online Video Consultation">Online Video Consultation</option>
              <option value="In-Person Clinic Visit (Lunawada)">In-Person Clinic Visit (Lunawada)</option>
            </select>
          </div>
          <div>
            <label for="fbHealthFocus" id="fbFocusLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Health Focus *</label>
            <select id="fbHealthFocus" class="w-full px-3.5 py-2.5 rounded-xl border border-[#EAE3D3] bg-[#FAF8F2] text-sm focus:outline-none focus:ring-2 focus:ring-[#164E3B]">
              <option value="General Ayurvedic Consultation">General Ayurvedic Consultation</option>
              <option value="Digestive Health">Digestive Health</option>
              <option value="Joint &amp; Musculoskeletal Care">Joint &amp; Musculoskeletal Care</option>
              <option value="Women's Health">Women's Health</option>
              <option value="Stress &amp; Sleep Management">Stress &amp; Sleep Management</option>
              <option value="Lifestyle &amp; Diet Guidance">Lifestyle &amp; Diet Guidance</option>
            </select>
          </div>
        </div>

        <div>
          <span id="fbRatingLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Consultation Experience Rating (Optional)</span>
          <div id="fbStarsRow" class="flex items-center gap-1.5">
            ${[1, 2, 3, 4, 5].map(n => `
              <button type="button" onclick="setFeedbackRating(${n})" data-star="${n}" aria-label="Rate ${n} out of 5 stars"
                class="fb-star-btn px-2.5 py-1 rounded-lg border border-[#EAE3D3] bg-[#FAF8F2] text-stone-400 text-lg leading-none hover:border-[#C85A0A] transition-colors">★</button>
            `).join('')}
            <button type="button" onclick="setFeedbackRating(0)" class="ml-2 text-xs text-[#3F4D46] hover:underline">Clear</button>
          </div>
        </div>

        <div>
          <label for="fbMessage" id="fbMessageLabel" class="block text-sm font-semibold text-[#26312B] mb-1">Your Consultation Experience *</label>
          <textarea id="fbMessage" rows="3" required minlength="1" maxlength="600" placeholder="Share how the consultation, explanation, or guidance helped you..."
            class="w-full px-3.5 py-2.5 rounded-xl border border-[#EAE3D3] bg-[#FAF8F2] text-sm focus:outline-none focus:ring-2 focus:ring-[#164E3B]"></textarea>
        </div>

        <label class="flex items-start gap-2.5 p-3 rounded-xl bg-[#FAF8F2] border border-[#EAE3D3] cursor-pointer">
          <input type="checkbox" id="fbShowNameCheck" class="mt-0.5 rounded border-stone-300 text-[#164E3B] focus:ring-[#164E3B]">
          <span id="fbShowNameLabel" class="text-xs text-[#36443D] leading-snug">
            Show my name publicly with this review (leave unchecked to hide my name as 'Verified Patient').
          </span>
        </label>

        <label class="flex items-start gap-2.5 p-3 rounded-xl bg-[#FAF8F2] border border-[#EAE3D3] cursor-pointer">
          <input type="checkbox" id="fbConsentCheck" class="mt-0.5 rounded border-stone-300 text-[#164E3B] focus:ring-[#164E3B]">
          <span id="fbConsentLabel" class="text-xs text-[#36443D] leading-snug">
            I confirm this is my genuine consultation experience and give consent for Dr. Apkesha Patel to publish it on Ayurveda Apeksha after verification.
          </span>
        </label>

        <div id="fbErrorBox" class="hidden p-3 rounded-xl bg-red-50 border border-red-200 text-red-700 text-xs font-medium"></div>

        <button type="submit" id="fbSubmitBtn"
          class="w-full py-3 px-5 rounded-xl bg-[#164E3B] hover:bg-[#123B2F] text-white font-semibold text-[15px] transition-colors flex items-center justify-center gap-2 shadow-sm">
          <i data-lucide="send" class="w-4 h-4 text-white"></i>
          <span id="fbSubmitBtnText">Submit Feedback for Review</span>
        </button>

        <div class="pt-1 text-center">
          <a href="https://wa.me/918347675394?text=Namaste%20Dr.%20Apkesha%20Patel%2C%20I%20would%20like%20to%20share%20my%20consultation%20feedback%3A%20" target="_blank" rel="noopener noreferrer"
            class="inline-flex items-center gap-1.5 text-xs font-semibold text-[#164E3B] hover:underline">
            <span id="fbWhatsAppAltText">Prefer WhatsApp? Send feedback directly</span>
            <i data-lucide="external-link" class="w-3.5 h-3.5"></i>
          </a>
        </div>
      </form>

      <div id="fbSuccessState" class="hidden py-6 text-center space-y-3">
        <div class="w-12 h-12 rounded-full bg-[#E7EFE7] text-[#164E3B] flex items-center justify-center mx-auto check-pop-badge">
          <svg class="w-7 h-7 svg-check-draw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M5 13l4 4L19 7" />
          </svg>
        </div>
        <h4 id="fbSuccessTitle" class="text-lg font-bold text-[#26312B]">Thank You for Sharing Your Feedback</h4>
        <p id="fbSuccessMsg" class="text-sm text-[#36443D] leading-relaxed max-w-sm mx-auto">
          Your experience has been safely received and sent to Dr. Apkesha Patel for verification. Once approved, it will appear under Trusted by Our Patients.
        </p>
        <button type="button" onclick="closeFeedbackModal()" class="mt-2 px-6 py-2.5 rounded-xl bg-[#164E3B] hover:bg-[#123B2F] text-white text-sm font-semibold">
          Done
        </button>
      </div>
    </div>
  `;

  document.body.appendChild(modal);
  document.getElementById('patientFeedbackForm')?.addEventListener('submit', submitPatientFeedback);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeFeedbackModal();
  });
  return modal;
}

function setFeedbackRating(rating) {
  selectedFeedbackRating = rating;
  document.querySelectorAll('#fbStarsRow .fb-star-btn').forEach(btn => {
    const val = Number(btn.getAttribute('data-star'));
    const active = rating > 0 && val <= rating;
    btn.classList.toggle('text-[#C85A0A]', active);
    btn.classList.toggle('border-[#C85A0A]', active);
    btn.classList.toggle('bg-[#FFF3E7]', active);
    btn.classList.toggle('text-stone-400', !active);
    btn.classList.toggle('border-[#EAE3D3]', !active);
    btn.classList.toggle('bg-[#FAF8F2]', !active);
  });
}

function openFeedbackModal() {
  const modal = ensureFeedbackModal();
  const dict = I18N[currentLang] || I18N.en;
  const setText = (id, key) => {
    const el = document.getElementById(id);
    if (el && dict[key]) el.textContent = dict[key];
  };
  setText('fbModalTitle', 'fbModalTitle');
  setText('fbModalSub', 'fbModalSub');
  setText('fbNameLabel', 'fbNameLabel');
  setText('fbPhoneLabel', 'fbPhoneLabel');
  setText('fbModeLabel', 'fbModeLabel');
  setText('fbFocusLabel', 'fbFocusLabel');
  setText('fbRatingLabel', 'fbRatingLabel');
  setText('fbMessageLabel', 'fbMessageLabel');
  setText('fbShowNameLabel', 'fbShowNameLabel');
  setText('fbConsentLabel', 'fbConsentLabel');
  setText('fbSubmitBtnText', 'fbSubmitBtn');
  setText('fbWhatsAppAltText', 'fbWhatsAppAlt');
  setText('fbSuccessTitle', 'fbSuccessTitle');
  setText('fbSuccessMsg', 'fbSuccessMsg');

  const form = document.getElementById('patientFeedbackForm');
  const success = document.getElementById('fbSuccessState');
  const errBox = document.getElementById('fbErrorBox');
  if (form) { form.reset(); form.classList.remove('hidden'); }
  if (success) success.classList.add('hidden');
  if (errBox) { errBox.textContent = ''; errBox.classList.add('hidden'); }
  setFeedbackRating(0);

  modal.classList.remove('hidden');
  initLucideIcons();
}

function closeFeedbackModal() {
  document.getElementById('patientFeedbackModal')?.classList.add('hidden');
}

async function submitPatientFeedback(e) {
  e.preventDefault();
  const errBox = document.getElementById('fbErrorBox');
  const btn = document.getElementById('fbSubmitBtn');
  const name = (document.getElementById('fbPatientName')?.value || '').trim();
  const phone = (document.getElementById('fbPatientPhone')?.value || '').trim();
  const mode = (document.getElementById('fbConsultationType')?.value || '').trim();
  const focus = (document.getElementById('fbHealthFocus')?.value || '').trim();
  const message = (document.getElementById('fbMessage')?.value || '').trim();
  const showName = Boolean(document.getElementById('fbShowNameCheck')?.checked);
  const consent = Boolean(document.getElementById('fbConsentCheck')?.checked);

  const showErr = (msg) => {
    if (!errBox) return;
    errBox.textContent = msg;
    errBox.classList.remove('hidden');
  };

  if (errBox) errBox.classList.add('hidden');
  if (name.length < 1) return showErr(t('fbErrName', 'Please enter your name or initials.'));
  if (message.length < 1) return showErr(t('fbErrMsg', 'Please enter your feedback message.'));
  if (containsBannedFeedbackWords(message) || containsBannedFeedbackWords(name)) {
    return showErr(t('fbErrBanned', 'Your feedback contains restricted or inappropriate words and cannot be published. Please use respectful language.'));
  }
  if (!consent) return showErr(t('fbErrConsent', 'Please check the consent box so we know you agree to publish your feedback.'));

  if (btn) btn.disabled = true;
  try {
    const res = await fetch('/api/testimonials', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        patient_name: name,
        phone: phone,
        consultation_type: mode,
        health_focus: focus,
        rating: selectedFeedbackRating > 0 ? selectedFeedbackRating : null,
        message: message,
        show_name: showName,
        consent_given: consent
      })
    });
    const data = await res.json();
    if (!res.ok || !data.success) {
      showErr(data.error || 'Could not submit feedback. Please check your details.');
      return;
    }
    if (data.testimonial) {
      approvedTestimonials = [data.testimonial, ...(approvedTestimonials || []).filter(tItem => tItem.id !== data.testimonial.id)];
      renderTestimonials();
    }
    await loadApprovedTestimonials();
    document.getElementById('patientFeedbackForm')?.classList.add('hidden');
    document.getElementById('fbSuccessState')?.classList.remove('hidden');
    initLucideIcons();
  } catch (err) {
    showErr('Network error while submitting feedback. Please try again.');
  } finally {
    if (btn) btn.disabled = false;
  }
}

function selectServiceForBooking(serviceId) {
  const select = document.getElementById('healthConcern');
  const formEl = document.getElementById('appointmentForm');
  if (select && formEl) {
    select.value = serviceId;
    saveBookingDraft();
    updateLiveBookingPreview();
    formEl.scrollIntoView({ behavior: 'smooth' });
    return;
  }
  const target = `/book-appointment?service=${encodeURIComponent(serviceId)}`;
  if (window.location.protocol === 'file:') {
    window.location.href = `book-appointment.html?service=${encodeURIComponent(serviceId)}`;
  } else {
    performPageSwap(target, '', true);
  }
}

function applyBookingQueryParams() {
  const formEl = document.getElementById('appointmentForm');
  if (!formEl) return;
  try {
    const params = new URLSearchParams(window.location.search);
    const modeParam = (params.get('mode') || '').toLowerCase();
    const serviceParam = (params.get('service') || '').toLowerCase();
    let modeChanged = false;
    if (modeParam === 'clinic' || modeParam === 'offline') {
      const r = document.querySelector('input[name="consultationMode"][value="clinic"]');
      if (r) { r.checked = true; modeChanged = true; }
    } else if (modeParam === 'online') {
      const r = document.querySelector('input[name="consultationMode"][value="online"]');
      if (r) { r.checked = true; modeChanged = true; }
    }
    if (serviceParam) {
      const sel = document.getElementById('healthConcern');
      if (sel && Array.from(sel.options).some(o => o.value === serviceParam)) {
        sel.value = serviceParam;
      }
    }
    if (modeChanged) {
      updateBookingFeeLabel();
      updateTimeSlotsUI();
    }
    if (modeChanged || serviceParam) {
      updateLiveBookingPreview();
    }
    const prakritiParam = (params.get('prakriti') || localStorage.getItem('ayurveda_last_prakriti') || '').trim().toLowerCase();
    applyAttachedPrakritiBanner(prakritiParam);
  } catch (e) {}
}

function applyAttachedPrakritiBanner(doshaKey) {
  const banner = document.getElementById('prakritiAttachedBanner');
  const txt = document.getElementById('prakritiAttachedText');
  if (!banner || !txt) return;
  const labels = {
    vata: 'Pre-Consultation Prakriti Check: Vata Dominant (Air & Ether)',
    pitta: 'Pre-Consultation Prakriti Check: Pitta Dominant (Fire & Water)',
    kapha: 'Pre-Consultation Prakriti Check: Kapha Dominant (Earth & Water)'
  };
  if (!labels[doshaKey]) {
    banner.classList.add('hidden');
    return;
  }
  window._attachedPrakriti = doshaKey;
  txt.textContent = labels[doshaKey];
  banner.classList.remove('hidden');
  const notesEl = document.getElementById('patientNotes');
  if (notesEl && !notesEl.value.trim()) {
    notesEl.placeholder = `Briefly share your symptoms or health goal (Prakriti self-check: ${doshaKey.toUpperCase()} tendency noted)...`;
  }
}

function clearAttachedPrakriti() {
  localStorage.removeItem('ayurveda_last_prakriti');
  window._attachedPrakriti = '';
  document.getElementById('prakritiAttachedBanner')?.classList.add('hidden');
}

async function loadHeroNextSlotBadge() {
  const pill = document.getElementById('heroNextSlotPill');
  const textEl = document.getElementById('heroNextSlotText');
  if (!pill || !textEl) return;
  try {
    const res = await fetch('/api/slots/next');
    const data = await res.json();
    if (!res.ok || !data.success) return;
    const pick = data.next_online || data.next_clinic;
    if (!pick || !pick.date || !pick.start_time) return;
    const modeSuffix = data.next_online ? 'Online' : 'Clinic';
    const dayLbl = pick.is_today
      ? (currentLang === 'gu' ? 'આજે' : (currentLang === 'hi' ? 'आज' : 'Today'))
      : (pick.is_tomorrow ? (currentLang === 'gu' ? 'આવતીકાલે' : (currentLang === 'hi' ? 'कल' : 'Tomorrow')) : pick.date);
    const prefix = t('nextSlotPrefix', 'Next Open Slot:');
    textEl.textContent = `${prefix} ${dayLbl} • ${pick.start_time} IST (${modeSuffix})`;
    pill.href = `/book-appointment?mode=${data.next_online ? 'online' : 'clinic'}`;
    pill.classList.remove('hidden');
    initLucideIcons();
  } catch (err) {
    // Non-blocking decorative enhancement
  }
}

function renderFaqs() {
  const container = document.getElementById('faqsAccordion');
  if (!container) return;

  container.innerHTML = FAQS_DATA.map(f => {
    const q = f.q[currentLang] || f.q.en;
    const a = f.a[currentLang] || f.a.en;
    return `
      <div class="border border-[#EDE5D5] rounded-2xl overflow-hidden bg-white shadow-luxury-sm">
        <button type="button" onclick="toggleFaqItem(this)" class="w-full px-5 py-3.5 text-left font-semibold text-[#23302A] flex items-center justify-between gap-4 hover:bg-[#FAF8F1] transition-colors" aria-expanded="false">
          <span class="text-[15.5px] leading-snug">${escapeHtml(q)}</span>
          <i data-lucide="chevron-down" class="faq-icon w-4 h-4 text-[#174C3C] flex-shrink-0"></i>
        </button>
        <div class="faq-panel">
          <div class="faq-panel-inner">
            <div class="faq-content px-5 pb-4 text-[15px] text-[#36443D] leading-relaxed border-t border-stone-100 pt-3 bg-[#FAF8F1]/40">
              ${escapeHtml(a)}
            </div>
          </div>
        </div>
      </div>
    `;
  }).join('');
  initLucideIcons();
}

function toggleFaqItem(btn) {
  const panel = btn.nextElementSibling;
  const icon = btn.querySelector('.faq-icon');
  const isOpen = panel && panel.classList.contains('is-open');

  document.querySelectorAll('#faqsAccordion .faq-panel').forEach(p => p.classList.remove('is-open'));
  document.querySelectorAll('#faqsAccordion .faq-icon').forEach(i => i.classList.remove('rotate-180'));
  document.querySelectorAll('#faqsAccordion button[aria-expanded]').forEach(b => b.setAttribute('aria-expanded', 'false'));

  if (!isOpen && panel) {
    panel.classList.add('is-open');
    if (icon) icon.classList.add('rotate-180');
    btn.setAttribute('aria-expanded', 'true');
  }
}

// ============================================================
// LOCAL BOOKING HISTORY (FOR MY BOOKINGS LOOKUP ONLY)
// ============================================================
function loadAppointments() {
  const saved = localStorage.getItem('ayur_appointments_v2');
  if (saved) {
    try {
      appointments = JSON.parse(saved);
      if (!Array.isArray(appointments)) appointments = [];
    } catch (e) {
      appointments = [];
    }
  }
  updateBookingsBadge();
}

function saveAppointments() {
  // Store only minimal booking reference metadata locally (never store sensitive clinical history in localStorage)
  const minimal = (appointments || []).slice(0, 20).map(a => ({
    id: a.id,
    patient_name: a.patient_name,
    phone: a.phone,
    email: a.email || '',
    language: a.language || 'English',
    consultation_mode: a.consultation_mode,
    appointment_date: a.appointment_date,
    time_slot: a.time_slot,
    fee: a.fee,
    status: a.status,
    payment_status: a.payment_status,
    transaction_id: a.transaction_id || '',
    order_id: a.order_id || ''
  }));
  localStorage.setItem('ayur_appointments_v2', JSON.stringify(minimal));
  updateBookingsBadge();
}

function updateBookingsBadge() {
  document.querySelectorAll('.my-bookings-count').forEach(b => {
    b.textContent = appointments.length > 0 ? `(${appointments.length})` : '';
  });
}

// ============================================================
// DATE & LIVE SLOT AVAILABILITY
// ============================================================
function getTodayLocalStr() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

function initDateInput() {
  const dateInput = document.getElementById('appointmentDate');
  if (!dateInput) return;

  const minDate = getTodayLocalStr();
  dateInput.min = minDate;
  if (!dateInput.value || dateInput.value < minDate) {
    dateInput.value = minDate;
  }

  const maxDateObj = new Date();
  maxDateObj.setDate(maxDateObj.getDate() + (doctorData.bookingWindowDays || 14));
  const maxDate = `${maxDateObj.getFullYear()}-${String(maxDateObj.getMonth() + 1).padStart(2, '0')}-${String(maxDateObj.getDate()).padStart(2, '0')}`;
  dateInput.max = maxDate;

  if (!dateInput.dataset.slotBound) {
    dateInput.dataset.slotBound = 'true';
    dateInput.addEventListener('change', () => updateTimeSlotsUI());
  }
}

async function updateTimeSlotsUI() {
  const container = document.getElementById('timeSlotsContainer');
  if (!container) return;

  const mode = document.querySelector('input[name="consultationMode"]:checked')?.value || 'online';
  const normMode = mode.toLowerCase().includes('online') ? 'online' : 'offline';
  const dateInput = document.getElementById('appointmentDate');
  const selectedDate = dateInput?.value || getTodayLocalStr();

  container.innerHTML = `<div class="col-span-full py-4 text-center text-xs text-stone-500">Loading available time slots...</div>`;

  try {
    const res = await fetch(`/api/slots?date=${encodeURIComponent(selectedDate)}&mode=${encodeURIComponent(normMode)}`);
    const data = await res.json();
    if (!res.ok || !data.success || !Array.isArray(data.slots)) {
      throw new Error(data.error || 'Could not load slots');
    }

    const rawSlots = data.slots;
    const openSlots = rawSlots.filter(s => s.is_available && !s.is_booked && !s.is_past);

    if (data.is_blocked || openSlots.length === 0) {
      container.innerHTML = `
        <div class="col-span-full p-4 rounded-2xl bg-amber-50 border border-amber-200 text-amber-900 text-xs text-center space-y-1">
          <div class="font-bold flex items-center justify-center gap-1.5">
            <i data-lucide="calendar-x" class="w-4 h-4"></i>
            <span>${escapeHtml(t('noSlotsTitle'))}</span>
          </div>
          <p class="text-stone-600">${escapeHtml(data.blocked_reason || t('noSlotsDesc'))}</p>
        </div>
      `;
      initLucideIcons();
      return;
    }

    let preferredSlot = '';
    try {
      const savedDraft = JSON.parse(sessionStorage.getItem('ayur_booking_draft_v1') || 'null');
      if (savedDraft && savedDraft.timeSlot) preferredSlot = savedDraft.timeSlot;
    } catch (e) {}
    const preferredAvailable = preferredSlot && rawSlots.some(s => s.time_slot === preferredSlot && !s.is_booked && !s.is_past && s.is_available);

    let hasSelected = false;
    container.innerHTML = rawSlots.map(s => {
      const isBooked = !!s.is_booked;
      const isPast = !!s.is_past;
      const isOff = !s.is_available;
      const isDisabled = isBooked || isOff || isPast;
      const shouldCheck = !isDisabled && (preferredAvailable ? s.time_slot === preferredSlot : !hasSelected);
      if (shouldCheck) hasSelected = true;

      if (isDisabled) {
        const badgeText = isBooked ? t('slotBooked') : (isPast ? t('slotPast') : t('slotOff'));
        return `
          <div class="px-3.5 py-2.5 rounded-xl border border-stone-200 bg-stone-100/80 text-stone-400 text-xs font-medium flex items-center justify-between gap-2 cursor-not-allowed">
            <span class="whitespace-nowrap">${escapeHtml(s.time_slot)}</span>
            <span class="text-[9px] px-1.5 py-0.5 rounded font-bold uppercase flex-shrink-0 ${isBooked ? 'bg-red-100 text-red-700' : 'bg-stone-200 text-stone-600'}">${escapeHtml(badgeText)}</span>
          </div>
        `;
      }

      return `
        <label class="cursor-pointer">
          <input type="radio" name="timeSlot" value="${escapeHtml(s.time_slot)}" class="sr-only peer" ${shouldCheck ? 'checked' : ''} required>
          <div class="px-3.5 py-2.5 rounded-xl border border-stone-200 bg-white text-charcoal text-xs font-semibold peer-checked:bg-[#164E3B] peer-checked:text-[#FAF8F2] peer-checked:border-[#164E3B] hover:border-[#164E3B]/50 transition-all flex items-center justify-between gap-2">
            <span class="whitespace-nowrap">${escapeHtml(s.time_slot)}</span>
            <span class="w-2 h-2 rounded-full bg-emerald-500 peer-checked:bg-[#B89B62] flex-shrink-0"></span>
          </div>
        </label>
      `;
    }).join('');
    initLucideIcons();
    updateLiveBookingPreview();
  } catch (err) {
    container.innerHTML = `
      <div class="col-span-full p-4 rounded-2xl bg-red-50 border border-red-200 text-red-800 text-xs text-center">
        Unable to load live slot availability from server. Please refresh or contact +91 83476 75394.
      </div>
    `;
  }
}

function setupEventListeners() {
  document.querySelectorAll('input[name="consultationMode"]:not([data-bound="true"])').forEach(radio => {
    radio.setAttribute('data-bound', 'true');
    radio.addEventListener('change', () => {
      updateTimeSlotsUI();
      updateBookingFeeLabel();
    });
  });

  const form = document.getElementById('appointmentForm');
  if (form && !form.dataset.bound) {
    form.dataset.bound = 'true';
    form.addEventListener('submit', handleAppointmentSubmit);
    form.addEventListener('input', () => {
      updateLiveBookingPreview();
      saveBookingDraft();
    });
    form.addEventListener('change', () => {
      updateLiveBookingPreview();
      saveBookingDraft();
    });
  }

  initIntakeSectionListeners();
  restoreBookingDraft();

  const notesEl = document.getElementById('patientNotes');
  const countEl = document.getElementById('reasonCharCount');
  if (notesEl && !notesEl.dataset.bound) {
    notesEl.dataset.bound = 'true';
    notesEl.addEventListener('input', () => {
      if (countEl) countEl.textContent = `${notesEl.value.length} / 1000`;
    });
  }

  const contactForm = document.getElementById('contactForm');
  if (contactForm && !contactForm.dataset.bound) {
    contactForm.dataset.bound = 'true';
    contactForm.addEventListener('submit', handleContactSubmit);
  }

  updateBookingFeeLabel();
  updateTimeSlotsUI();
}

function setContactFormStatus(msg, isError = false) {
  let statusEl = document.getElementById('contactFormStatus');
  const form = document.getElementById('contactForm');
  if (!statusEl && form) {
    statusEl = document.createElement('div');
    statusEl.id = 'contactFormStatus';
    form.prepend(statusEl);
  }
  if (!statusEl) return;
  if (!msg) {
    statusEl.className = 'hidden';
    statusEl.textContent = '';
    return;
  }
  statusEl.className = isError
    ? 'p-3.5 rounded-xl bg-red-50 border border-red-200 text-red-800 text-xs font-medium'
    : 'p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-medium';
  statusEl.textContent = msg;
}

async function handleContactSubmit(e) {
  e.preventDefault();
  const form = e.target;
  if (form?.dataset.submitting === 'true') return;

  setContactFormStatus('');
  const nameEl = document.getElementById('contactName');
  const phoneEl = document.getElementById('contactPhone');
  const emailEl = document.getElementById('contactEmail');
  const msgEl = document.getElementById('contactMessage');

  const name = nameEl?.value.trim() || '';
  const phone = phoneEl?.value.trim() || '';
  const email = emailEl?.value.trim() || '';
  const msg = msgEl?.value.trim() || '';

  if (!name || name.length < 2) {
    const errText = t('errNameRequired', 'Please enter your full name (minimum 2 characters).');
    setContactFormStatus(errText, true);
    showToast(errText, true);
    nameEl?.focus();
    return;
  }

  const validPhone = normalizePhoneInput(phone);
  if (!validPhone) {
    const errText = t('errPhoneInvalid', 'Please enter a valid 10-digit Indian mobile number starting with 6–9.');
    setContactFormStatus(errText, true);
    showToast(errText, true);
    phoneEl?.focus();
    return;
  }

  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
    const errText = t('errEmailInvalid', 'Please enter a valid email address.');
    setContactFormStatus(errText, true);
    showToast(errText, true);
    emailEl?.focus();
    return;
  }

  if (!msg || msg.length < 5) {
    const errText = 'Please enter a brief message or question (minimum 5 characters).';
    setContactFormStatus(errText, true);
    showToast(errText, true);
    msgEl?.focus();
    return;
  }

  const submitBtn = form.querySelector('button[type="submit"]');
  const originalBtnHtml = submitBtn ? submitBtn.innerHTML : '';
  form.dataset.submitting = 'true';
  if (submitBtn) {
    submitBtn.disabled = true;
    submitBtn.classList.add('opacity-70', 'cursor-not-allowed');
    submitBtn.innerHTML = '<span>Sending Inquiry...</span>';
  }

  try {
    const res = await fetch('/api/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, phone: validPhone, email, message: msg, subject: 'Website Patient Inquiry' })
    });
    const data = await res.json().catch(() => ({}));
    if (res.status === 429) {
      throw new Error(data.error || 'Too many submissions in a short window. Please wait a minute or use WhatsApp.');
    }
    if (!res.ok || !data.success) {
      throw new Error(data.error || 'Could not submit inquiry.');
    }
    const okMsg = currentLang === 'gu'
      ? 'તમારો સંદેશ સફળતાપૂર્વક મોકલવામાં આવ્યો છે.'
      : (currentLang === 'hi'
        ? 'आपका संदेश सफलतापूर्वक भेजा गया है।'
        : 'Your inquiry has been received by Dr. Apkesha Patel’s desk.');
    setContactFormStatus(okMsg, false);
    showToast(okMsg);
    form.reset();
  } catch (err) {
    const errMsg = err.message || 'Could not send inquiry. Please contact via WhatsApp.';
    setContactFormStatus(errMsg, true);
    showToast(errMsg, true);
  } finally {
    delete form.dataset.submitting;
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.classList.remove('opacity-70', 'cursor-not-allowed');
      submitBtn.innerHTML = originalBtnHtml;
      initLucideIcons();
    }
  }
}

function updateBookingFeeLabel() {
  const mode = document.querySelector('input[name="consultationMode"]:checked')?.value || 'online';
  const feeLabel = document.getElementById('bookingModeFee');
  const typeLabel = document.getElementById('bookingModeLabel');

  if (mode === 'online') {
    if (feeLabel) feeLabel.textContent = `₹${doctorData.onlineFee}`;
    if (typeLabel) typeLabel.textContent = t('formModeOnline', 'Online Video Consultation');
  } else {
    if (feeLabel) feeLabel.textContent = `₹${doctorData.inClinicFee}`;
    if (typeLabel) typeLabel.textContent = t('formModeOffline', 'In-Person Clinic Visit (Lunawada)');
  }
  updateLiveBookingPreview();
}

function setBookingFormError(msg) {
  let errEl = document.getElementById('bookingFormError');
  if (!errEl) {
    const form = document.getElementById('appointmentForm');
    if (form) {
      errEl = document.createElement('div');
      errEl.id = 'bookingFormError';
      errEl.className = 'p-3.5 rounded-xl bg-red-50 border border-red-200 text-red-800 text-xs font-medium';
      form.prepend(errEl);
    }
  }
  if (!errEl) return;
  if (!msg) {
    errEl.classList.add('hidden');
    errEl.textContent = '';
  } else {
    errEl.textContent = msg;
    errEl.classList.remove('hidden');
    errEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
}

function normalizePhoneInput(raw) {
  let digits = String(raw || '').replace(/\D/g, '');
  if (digits.length === 12 && digits.startsWith('91')) digits = digits.slice(2);
  if (digits.length === 11 && digits.startsWith('0')) digits = digits.slice(1);
  if (digits.length !== 10 || !/^[6-9]\d{9}$/.test(digits) || /^(\d)\1{9}$/.test(digits)) {
    return null;
  }
  return digits;
}

function bindExclusiveChecklist(groupName, exclusiveValue, otherWrapId, otherInputId) {
  const boxes = Array.from(document.querySelectorAll(`input[name="${groupName}"]`));
  if (!boxes.length) return;

  const syncOtherBox = () => {
    const otherBox = boxes.find(b => b.value === 'Other');
    const wrap = document.getElementById(otherWrapId);
    const input = document.getElementById(otherInputId);
    const showOther = !!(otherBox && otherBox.checked);
    if (wrap) wrap.classList.toggle('hidden', !showOther);
    if (!showOther && input && wrap?.classList.contains('hidden')) {
      input.value = '';
    }
  };

  boxes.forEach(box => {
    if (box.dataset.intakeBound === 'true') return;
    box.dataset.intakeBound = 'true';
    box.addEventListener('change', () => {
      if (box.value === exclusiveValue && box.checked) {
        boxes.forEach(other => {
          if (other.value !== exclusiveValue) other.checked = false;
        });
      } else if (box.value !== exclusiveValue && box.checked) {
        const excl = boxes.find(b => b.value === exclusiveValue);
        if (excl) excl.checked = false;
      }
      syncOtherBox();
      saveBookingDraft();
    });
  });
  syncOtherBox();
}

function updateKnownAllergiesUI() {
  const checked = document.querySelector('input[name="allergyStatus"]:checked')?.value || '';
  const wrap = document.getElementById('knownAllergiesDetailsWrap');
  const detailsInput = document.getElementById('knownAllergiesDetails');
  const showDetails = checked === 'Known allergies' || checked === 'Other / Specify';
  if (wrap) wrap.classList.toggle('hidden', !showDetails);
  if (!showDetails && detailsInput) detailsInput.value = '';
}

function initIntakeSectionListeners() {
  const ageInput = document.getElementById('patientAge');
  if (ageInput && ageInput.dataset.intakeBound !== 'true') {
    ageInput.dataset.intakeBound = 'true';
    ageInput.addEventListener('keydown', (ev) => {
      if (['-', '+', 'e', 'E', '.'].includes(ev.key)) ev.preventDefault();
    });
    ageInput.addEventListener('input', () => {
      const cleaned = ageInput.value.replace(/\D/g, '').slice(0, 3);
      if (cleaned !== ageInput.value) ageInput.value = cleaned;
      if (cleaned !== '' && parseInt(cleaned, 10) > 120) ageInput.value = '120';
    });
  }

  bindExclusiveChecklist('pastHistory', 'No Previous Medical History', 'pastHistoryOtherWrap', 'pastHistoryOther');
  bindExclusiveChecklist('comorbidities', 'None', 'comorbiditiesOtherWrap', 'comorbiditiesOther');

  document.querySelectorAll('input[name="allergyStatus"]').forEach(r => {
    if (r.dataset.intakeBound === 'true') return;
    r.dataset.intakeBound = 'true';
    r.addEventListener('change', () => {
      updateKnownAllergiesUI();
      saveBookingDraft();
    });
  });
  updateKnownAllergiesUI();
}

function saveBookingDraft() {
  const form = document.getElementById('appointmentForm');
  if (!form || typeof sessionStorage === 'undefined') return;
  try {
    const draft = {
      consultationMode: document.querySelector('input[name="consultationMode"]:checked')?.value || 'online',
      appointmentDate: document.getElementById('appointmentDate')?.value || '',
      healthConcern: document.getElementById('healthConcern')?.value || '',
      timeSlot: document.querySelector('input[name="timeSlot"]:checked')?.value || '',
      patientName: document.getElementById('patientName')?.value || '',
      patientAge: document.getElementById('patientAge')?.value || '',
      patientSex: document.getElementById('patientSex')?.value || '',
      patientPhone: document.getElementById('patientPhone')?.value || '',
      patientLang: document.getElementById('patientLang')?.value || 'English',
      patientEmail: document.getElementById('patientEmail')?.value || '',
      patientAddress: document.getElementById('patientAddress')?.value || '',
      pastHistory: Array.from(document.querySelectorAll('input[name="pastHistory"]:checked')).map(b => b.value),
      pastHistoryOther: document.getElementById('pastHistoryOther')?.value || '',
      comorbidities: Array.from(document.querySelectorAll('input[name="comorbidities"]:checked')).map(b => b.value),
      comorbiditiesOther: document.getElementById('comorbiditiesOther')?.value || '',
      currentMedications: document.getElementById('currentMedications')?.value || '',
      allergyStatus: document.querySelector('input[name="allergyStatus"]:checked')?.value || '',
      knownAllergiesDetails: document.getElementById('knownAllergiesDetails')?.value || '',
      patientNotes: document.getElementById('patientNotes')?.value || ''
    };
    sessionStorage.setItem('ayur_booking_draft_v1', JSON.stringify(draft));
  } catch (e) {}
}

function restoreBookingDraft() {
  const form = document.getElementById('appointmentForm');
  if (!form || typeof sessionStorage === 'undefined') return;
  let raw = '';
  try {
    raw = sessionStorage.getItem('ayur_booking_draft_v1') || '';
  } catch (e) {
    return;
  }
  if (!raw) return;
  try {
    const d = JSON.parse(raw);
    if (!d || typeof d !== 'object') return;
    if (d.consultationMode) {
      const mRadio = document.querySelector(`input[name="consultationMode"][value="${d.consultationMode}"]`);
      if (mRadio) mRadio.checked = true;
    }
    const setVal = (id, val) => {
      const el = document.getElementById(id);
      if (el && val !== undefined && val !== null && val !== '') el.value = val;
    };
    setVal('appointmentDate', d.appointmentDate);
    setVal('healthConcern', d.healthConcern);
    setVal('patientName', d.patientName);
    setVal('patientAge', d.patientAge);
    setVal('patientSex', d.patientSex);
    setVal('patientPhone', d.patientPhone);
    setVal('patientLang', d.patientLang);
    setVal('patientEmail', d.patientEmail);
    setVal('patientAddress', d.patientAddress);
    setVal('currentMedications', d.currentMedications);
    setVal('patientNotes', d.patientNotes);
    const notesCount = document.getElementById('reasonCharCount');
    if (notesCount && d.patientNotes) notesCount.textContent = `${d.patientNotes.length} / 1000`;

    if (Array.isArray(d.pastHistory)) {
      document.querySelectorAll('input[name="pastHistory"]').forEach(b => {
        b.checked = d.pastHistory.includes(b.value);
      });
    }
    setVal('pastHistoryOther', d.pastHistoryOther);
    document.getElementById('pastHistoryOtherWrap')?.classList.toggle(
      'hidden',
      !(Array.isArray(d.pastHistory) && d.pastHistory.includes('Other'))
    );

    if (Array.isArray(d.comorbidities)) {
      document.querySelectorAll('input[name="comorbidities"]').forEach(b => {
        b.checked = d.comorbidities.includes(b.value);
      });
    }
    setVal('comorbiditiesOther', d.comorbiditiesOther);
    document.getElementById('comorbiditiesOtherWrap')?.classList.toggle(
      'hidden',
      !(Array.isArray(d.comorbidities) && d.comorbidities.includes('Other'))
    );

    if (d.allergyStatus) {
      const ar = Array.from(document.querySelectorAll('input[name="allergyStatus"]')).find(x => x.value === d.allergyStatus);
      if (ar) ar.checked = true;
    }
    updateKnownAllergiesUI();
    setVal('knownAllergiesDetails', d.knownAllergiesDetails);
  } catch (e) {}
}

function clearBookingDraft() {
  try {
    if (typeof sessionStorage !== 'undefined') sessionStorage.removeItem('ayur_booking_draft_v1');
  } catch (e) {}
}

function collectIntakePayload() {
  const pastSelected = Array.from(document.querySelectorAll('input[name="pastHistory"]:checked')).map(b => b.value);
  const pastOther = document.getElementById('pastHistoryOther')?.value.trim() || '';
  const comSelected = Array.from(document.querySelectorAll('input[name="comorbidities"]:checked')).map(b => b.value);
  const comOther = document.getElementById('comorbiditiesOther')?.value.trim() || '';
  const allergyStatus = document.querySelector('input[name="allergyStatus"]:checked')?.value || '';
  const allergyDetails = document.getElementById('knownAllergiesDetails')?.value.trim() || '';
  return {
    past_medical_history: { selected: pastSelected, other: pastOther },
    comorbidities: { selected: comSelected, other: comOther },
    current_medications: document.getElementById('currentMedications')?.value.trim() || '',
    known_allergies: { status: allergyStatus, details: allergyDetails },
  };
}

async function handleAppointmentSubmit(e) {
  e.preventDefault();
  setBookingFormError('');

  const patientName = document.getElementById('patientName')?.value.trim() || '';
  const rawAge = document.getElementById('patientAge')?.value.trim() || '';
  const patientSex = document.getElementById('patientSex')?.value.trim() || '';
  const patientPhone = document.getElementById('patientPhone')?.value.trim() || '';
  const patientAddress = document.getElementById('patientAddress')?.value.trim() || '';
  const patientEmail = document.getElementById('patientEmail')?.value.trim() || '';
  const patientLang = document.getElementById('patientLang')?.value || 'English';
  const consultMode = document.querySelector('input[name="consultationMode"]:checked')?.value || 'online';
  const appointmentDate = document.getElementById('appointmentDate')?.value || '';
  const timeSlot = document.querySelector('input[name="timeSlot"]:checked')?.value || '';
  const healthConcern = document.getElementById('healthConcern')?.value.trim() || '';
  const patientNotes = document.getElementById('patientNotes')?.value.trim() || '';
  const intakeData = collectIntakePayload();

  if (!healthConcern) {
    setBookingFormError(t('errCategoryRequired'));
    document.getElementById('healthConcern')?.focus();
    return;
  }

  if (!patientName || patientName.length < 2) {
    setBookingFormError(t('errNameRequired'));
    document.getElementById('patientName')?.focus();
    return;
  }

  if (!/^\d+$/.test(rawAge) || Number(rawAge) < 0 || Number(rawAge) > 120) {
    setBookingFormError(t('errAgeInvalid'));
    document.getElementById('patientAge')?.focus();
    return;
  }
  const patientAge = parseInt(rawAge, 10);

  if (!patientSex) {
    setBookingFormError(t('errSexRequired'));
    document.getElementById('patientSex')?.focus();
    return;
  }

  const validDigits = normalizePhoneInput(patientPhone);
  if (!validDigits) {
    setBookingFormError(t('errPhoneInvalid'));
    document.getElementById('patientPhone')?.focus();
    return;
  }

  if (!patientAddress || patientAddress.length < 10) {
    setBookingFormError(t('errAddressRequired'));
    document.getElementById('patientAddress')?.focus();
    return;
  }

  if (patientEmail && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(patientEmail)) {
    setBookingFormError(t('errEmailInvalid'));
    document.getElementById('patientEmail')?.focus();
    return;
  }

  if (!intakeData.past_medical_history.selected.length) {
    setBookingFormError(t('errPastHistoryRequired'));
    document.querySelector('input[name="pastHistory"]')?.focus();
    return;
  }

  if (intakeData.past_medical_history.selected.includes('Other') && intakeData.past_medical_history.other.length < 2) {
    setBookingFormError(t('errPastOtherRequired'));
    document.getElementById('pastHistoryOther')?.focus();
    return;
  }

  if (!intakeData.comorbidities.selected.length) {
    setBookingFormError(t('errComorbRequired'));
    document.querySelector('input[name="comorbidities"]')?.focus();
    return;
  }

  if (intakeData.comorbidities.selected.includes('Other') && intakeData.comorbidities.other.length < 2) {
    setBookingFormError(t('errComorbOtherRequired'));
    document.getElementById('comorbiditiesOther')?.focus();
    return;
  }

  if (!intakeData.current_medications || intakeData.current_medications.length < 2) {
    setBookingFormError(t('errMedicationsRequired'));
    document.getElementById('currentMedications')?.focus();
    return;
  }

  if (!intakeData.known_allergies.status) {
    setBookingFormError(t('errAllergiesRequired'));
    document.querySelector('input[name="allergyStatus"]')?.focus();
    return;
  }

  if ((intakeData.known_allergies.status === 'Known allergies' || intakeData.known_allergies.status === 'Other / Specify')
      && intakeData.known_allergies.details.length < 2) {
    setBookingFormError(t('errAllergiesDetailsRequired'));
    document.getElementById('knownAllergiesDetails')?.focus();
    return;
  }

  const todayStr = getTodayLocalStr();
  if (!appointmentDate || appointmentDate < todayStr) {
    setBookingFormError(t('errDatePast'));
    document.getElementById('appointmentDate')?.focus();
    return;
  }

  if (!timeSlot) {
    setBookingFormError(t('errSlotRequired'));
    return;
  }

  if (!patientNotes || patientNotes.length < 10) {
    setBookingFormError(t('errReasonRequired'));
    document.getElementById('patientNotes')?.focus();
    return;
  }

  const isOnline = consultMode === 'online';
  const payload = {
    patient_name: patientName,
    patient_age: patientAge,
    patient_sex: patientSex,
    patient_address: patientAddress,
    phone: `+91 ${validDigits}`,
    email: patientEmail,
    language: patientLang,
    consultation_mode: isOnline ? 'Online Video Call' : 'In-Person (Lunawada)',
    appointment_date: appointmentDate,
    time_slot: timeSlot,
    health_concern: healthConcern,
    past_medical_history: intakeData.past_medical_history,
    comorbidities: intakeData.comorbidities,
    current_medications: intakeData.current_medications,
    known_allergies: intakeData.known_allergies,
    notes: patientNotes,
    reason_for_consultation: patientNotes,
    assessment_data: window.lastAssessmentData || null
  };

  const submitBtn = document.getElementById('btnSubmitBooking');
  const origBtnHtml = submitBtn ? submitBtn.innerHTML : '';
  if (submitBtn) {
    submitBtn.disabled = true;
    submitBtn.innerHTML = `<span class="inline-block animate-spin mr-1.5">⏳</span><span>${escapeHtml(t('loadingReserving'))}</span>`;
  }

  try {
    const res = await fetch('/api/appointments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const data = await res.json();

    if (!res.ok || !data.success || !data.appointment) {
      throw new Error(data.error || t('errServerBooking'));
    }

    const createdApp = data.appointment;
    appointments = [createdApp, ...appointments.filter(a => a.id !== createdApp.id)];
    saveAppointments();
    clearBookingDraft();
    updateTimeSlotsUI();

    if (data.payment_policy === 'request_only') {
      renderRequestSubmittedScreen(createdApp);
      e.target.reset();
      initDateInput();
      updateBookingFeeLabel();
      updateKnownAllergiesUI();
      return;
    }

    openPaymentCheckoutModal(createdApp, data);
  } catch (err) {
    setBookingFormError(err.message || t('errServerBooking'));
    showToast(err.message || t('errServerBooking'), true);
    updateTimeSlotsUI();
  } finally {
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.innerHTML = origBtnHtml;
      initLucideIcons();
    }
  }
}

// ============================================================
// AUTHENTIC RAZORPAY PAYMENT FLOW & CLINIC POLICY OPTIONS
// ============================================================
function ensureRazorpayLoaded() {
  return new Promise((resolve) => {
    if (typeof window.Razorpay !== 'undefined') return resolve(true);
    const s = document.createElement('script');
    s.src = 'https://checkout.razorpay.com/v1/checkout.js';
    s.onload = () => resolve(typeof window.Razorpay !== 'undefined');
    s.onerror = () => resolve(false);
    document.head.appendChild(s);
  });
}

window._bookingRegistry = window._bookingRegistry || {};

function launchRazorpayById(appId) {
  const rec = window._bookingRegistry && window._bookingRegistry[appId];
  if (rec) launchRazorpayForAppointment(rec);
}

function retryCheckoutById(appId) {
  const rec = (window._bookingRegistry && window._bookingRegistry[appId]) || appointments.find(a => a.id === appId);
  closeMyBookingsModal();
  if (rec) openPaymentCheckoutModal(rec);
}

function ensureBookingSuccessModal() {
  let modal = document.getElementById('bookingSuccessModal');
  let details = document.getElementById('bookingSuccessDetails');
  if (modal && details) return { modal, details };
  if (modal) modal.remove();
  modal = document.createElement('div');
  modal.id = 'bookingSuccessModal';
  modal.className = 'hidden fixed inset-0 z-50 overflow-y-auto bg-stone-900/60 backdrop-blur-xs flex items-start sm:items-center justify-center p-4 py-6';
  modal.innerHTML = `
    <div class="bg-white rounded-3xl max-w-lg w-full p-5 sm:p-6 shadow-2xl border border-beige relative my-auto">
      <div class="text-center pb-2"></div>
      <div id="bookingSuccessDetails" class="pt-2"></div>
    </div>
  `;
  document.body.appendChild(modal);
  details = document.getElementById('bookingSuccessDetails');
  return { modal, details };
}

function openPaymentCheckoutModal(appData, bookingMeta = {}) {
  const { modal, details } = ensureBookingSuccessModal();
  if (!modal || !details) return;

  if (appData && appData.id) {
    window._bookingRegistry[appData.id] = appData;
  }

  const isOnline = (appData.consultation_mode || '').toLowerCase().includes('online');
  const policy = bookingMeta.payment_policy || doctorData.paymentPolicy || 'required_all';
  const allowClinic = policy === 'online_required_clinic_optional' && !isOnline && (bookingMeta.allow_pay_at_clinic !== false);

  const header = modal.querySelector('.text-center.pb-2');
  if (header) {
    header.innerHTML = `
      <div class="w-10 h-10 rounded-full bg-[#E7EFE7] text-[#164E3B] flex items-center justify-center mx-auto mb-1.5 border border-[#A5B99A]">
        <i data-lucide="shield-check" class="w-5 h-5"></i>
      </div>
      <h3 class="font-sans text-xl font-bold text-[#26312B]">Complete Your Booking</h3>
      <p class="text-xs text-stone-500 mt-0.5">Slot temporarily held for 15 minutes • Ref: <strong class="font-mono text-[#164E3B]">${escapeHtml(appData.id)}</strong></p>
    `;
  }

  details.innerHTML = `
    <div class="space-y-3 text-xs">
      <div class="p-3.5 rounded-2xl bg-[#FAF8F2] border border-[#EAE3D3] space-y-1">
        <div class="flex justify-between"><span class="text-stone-500">Patient:</span><strong class="text-[#26312B]">${escapeHtml(appData.patient_name)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Mobile:</span><span>${escapeHtml(appData.phone)}</span></div>
        <div class="flex justify-between"><span class="text-stone-500">Consultation:</span><strong class="text-[#164E3B]">${escapeHtml(appData.consultation_mode)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Date &amp; Slot:</span><strong>${escapeHtml(appData.appointment_date)} (${escapeHtml(appData.time_slot)})</strong></div>
        <div class="flex justify-between pt-1.5 border-t border-[#EAE3D3] text-sm">
          <span class="font-semibold text-stone-700">Consultation Fee:</span>
          <strong class="font-bold text-[#164E3B]">₹${parseFloat(appData.fee).toFixed(0)}</strong>
        </div>
      </div>

      <div id="paymentActionStatus" class="hidden p-3 rounded-xl text-xs"></div>

      <div class="space-y-2">
        <button id="btnPayRazorpay" onclick="launchRazorpayById('${escapeHtml(appData.id)}')"
          class="w-full py-3 px-4 rounded-xl bg-[#164E3B] hover:bg-[#123B2F] text-white font-semibold text-sm flex items-center justify-center gap-2 shadow-sm transition-colors">
          <i data-lucide="lock" class="w-4 h-4 text-white"></i>
          <span>Pay ₹${parseFloat(appData.fee).toFixed(0)} Securely via Razorpay</span>
        </button>

        ${allowClinic ? `
          <button id="btnPayAtClinic" onclick='confirmPayAtClinic("${escapeHtml(appData.id)}")'
            class="w-full py-2.5 px-4 rounded-xl border border-[#164E3B] bg-white hover:bg-[#E7EFE7] text-[#164E3B] font-semibold text-xs flex items-center justify-center gap-2 transition-colors">
            <i data-lucide="building-2" class="w-4 h-4"></i>
            <span>Book In-Person &amp; Pay ₹${parseFloat(appData.fee).toFixed(0)} at Clinic</span>
          </button>
        ` : ''}

        <button onclick='cancelPendingCheckout("${escapeHtml(appData.id)}")'
          class="w-full py-1.5 text-stone-500 hover:text-stone-800 text-xs font-medium">
          Cancel &amp; Release Slot
        </button>
      </div>
    </div>
  `;

  modal.classList.remove('hidden');
  initLucideIcons();
}

function setPaymentActionStatus(html, type = 'info') {
  const el = document.getElementById('paymentActionStatus');
  if (!el) return;
  const styles = {
    info: 'bg-blue-50 border border-blue-200 text-blue-900',
    error: 'bg-red-50 border border-red-200 text-red-900',
    warning: 'bg-amber-50 border border-amber-200 text-amber-900'
  };
  el.className = `p-3.5 rounded-xl text-xs ${styles[type] || styles.info}`;
  el.innerHTML = html;
  el.classList.remove('hidden');
}

async function launchRazorpayForAppointment(appData) {
  const btn = document.getElementById('btnPayRazorpay');
  if (btn) btn.disabled = true;

  const modal = document.getElementById('bookingSuccessModal');
  if (modal && modal.classList.contains('hidden')) {
    openPaymentCheckoutModal(appData);
  }

  setPaymentActionStatus('Initializing secure Razorpay payment order...', 'info');

  try {
    const loaded = await ensureRazorpayLoaded();
    if (!loaded || typeof window.Razorpay === 'undefined') {
      throw new Error('Unable to load Razorpay Checkout script. Please check your internet connection.');
    }

    const orderRes = await fetch('/api/payments/razorpay/create-order', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ appointment_id: appData.id })
    });
    const orderData = await orderRes.json();

    if (!orderRes.ok || !orderData.success) {
      if (orderData.configured === false) {
        setPaymentActionStatus(`
          <strong>Payment Gateway Configuration Required</strong><br>
          ${escapeHtml(orderData.error)}<br>
          <span class="block mt-1.5">Your appointment reference <strong>${escapeHtml(appData.id)}</strong> is saved as <em>Pending Payment</em>. You can also coordinate directly on <a href="https://wa.me/${doctorData.whatsapp}?text=${encodeURIComponent('Hello Dr. Apkesha, I requested slot ' + appData.id + ' on ' + appData.appointment_date)}" target="_blank" class="underline font-semibold">WhatsApp</a>.</span>
        `, 'warning');
      } else {
        setPaymentActionStatus(escapeHtml(orderData.error || 'Failed to create Razorpay order.'), 'error');
      }
      if (btn) btn.disabled = false;
      return;
    }

    const options = {
      key: orderData.key,
      amount: orderData.amount,
      currency: orderData.currency || 'INR',
      name: 'Dr. Apkesha Patel',
      description: orderData.description || `Ayurvedic Consultation (${appData.id})`,
      order_id: orderData.order_id,
      prefill: orderData.prefill || {
        name: appData.patient_name,
        contact: appData.phone,
        email: appData.email || ''
      },
      theme: { color: '#174C3C' },
      handler: async function (response) {
        setPaymentActionStatus('Verifying payment signature with server...', 'info');
        try {
          const verifyRes = await fetch('/api/payments/razorpay/verify', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              appointment_id: appData.id,
              razorpay_order_id: response.razorpay_order_id,
              razorpay_payment_id: response.razorpay_payment_id,
              razorpay_signature: response.razorpay_signature,
              payment_method: 'Razorpay Online'
            })
          });
          const verifyData = await verifyRes.json();
          if (verifyRes.ok && verifyData.success) {
            const idx = appointments.findIndex(a => a.id === appData.id);
            if (idx >= 0) appointments[idx] = verifyData.appointment;
            else appointments.unshift(verifyData.appointment);
            saveAppointments();
            document.getElementById('appointmentForm')?.reset();
            initDateInput();
            updateBookingFeeLabel();
            updateTimeSlotsUI();
            renderPaymentSuccessScreen(verifyData.appointment, verifyData.payment, verifyData.email_status);
          } else {
            setPaymentActionStatus(`<strong>Verification Failed:</strong> ${escapeHtml(verifyData.error || 'Could not verify payment.')}`, 'error');
            if (btn) btn.disabled = false;
          }
        } catch (err) {
          setPaymentActionStatus('Network error while verifying payment. Please check My Bookings.', 'error');
          if (btn) btn.disabled = false;
        }
      },
      modal: {
        ondismiss: async function () {
          try {
            await fetch('/api/payments/razorpay/cancelled', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ appointment_id: appData.id, order_id: orderData.order_id })
            });
          } catch (_) {}
          updateTimeSlotsUI();
          setPaymentActionStatus('Payment window was closed before completion. Your slot reservation has been released. Click Pay again to retry or choose another slot.', 'warning');
          if (btn) btn.disabled = false;
        }
      }
    };

    const rzp = new window.Razorpay(options);
    rzp.on('payment.failed', async function (resp) {
      const desc = resp?.error?.description || 'Transaction declined by bank or cancelled.';
      try {
        await fetch('/api/payments/razorpay/failed', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            appointment_id: appData.id,
            order_id: orderData.order_id,
            error_code: resp?.error?.code || 'PAYMENT_FAILED',
            error_description: desc
          })
        });
      } catch (_) {}
      updateTimeSlotsUI();
      setPaymentActionStatus(`<strong>Payment Failed:</strong> ${escapeHtml(desc)}. You can retry payment or select another slot.`, 'error');
      if (btn) btn.disabled = false;
    });
    rzp.open();
  } catch (err) {
    setPaymentActionStatus(escapeHtml(err.message || 'Unable to launch payment checkout.'), 'error');
    if (btn) btn.disabled = false;
  }
}

async function confirmPayAtClinic(appId) {
  const btn = document.getElementById('btnPayAtClinic');
  if (btn) btn.disabled = true;
  try {
    const res = await fetch('/api/payments/pay-at-clinic', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ appointment_id: appId })
    });
    const data = await res.json();
    if (!res.ok || !data.success) {
      throw new Error(data.error || 'Could not confirm clinic booking.');
    }
    const idx = appointments.findIndex(a => a.id === appId);
    if (idx >= 0) appointments[idx] = data.appointment;
    else appointments.unshift(data.appointment);
    saveAppointments();
    document.getElementById('appointmentForm')?.reset();
    initDateInput();
    updateBookingFeeLabel();
    updateTimeSlotsUI();
    renderRequestSubmittedScreen(data.appointment, true);
  } catch (err) {
    setPaymentActionStatus(escapeHtml(err.message || 'Could not confirm clinic visit.'), 'error');
    if (btn) btn.disabled = false;
  }
}

async function cancelPendingCheckout(appId) {
  try {
    await fetch('/api/payments/razorpay/cancelled', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ appointment_id: appId })
    });
  } catch (_) {}
  updateTimeSlotsUI();
  closeBookingModal();
  showToast('Slot reservation released.');
}

function downloadAppointmentIcs() {
  const app = window._lastCalendarAppointment;
  if (!app || !app.appointment_date) return;
  try {
    const dateStr = String(app.appointment_date).trim();
    const startPart = String(app.time_slot || '05:00 PM').split('–')[0].split('-')[0].trim();
    const m = startPart.match(/(\d{1,2}):(\d{2})\s*(AM|PM)/i);
    const [yr, mo, dy] = dateStr.split('-').map(Number);
    let hr = 17, min = 0;
    if (m) {
      hr = parseInt(m[1], 10);
      min = parseInt(m[2], 10);
      const ap = m[3].toUpperCase();
      if (ap === 'PM' && hr < 12) hr += 12;
      if (ap === 'AM' && hr === 12) hr = 0;
    }
    // Convert IST (+05:30) to UTC timestamps cleanly
    const startUtc = new Date(Date.UTC(yr, mo - 1, dy, hr, min) - (330 * 60 * 1000));
    const endUtc = new Date(startUtc.getTime() + 30 * 60 * 1000);
    const fmt = (d) => d.toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z';
    const isOnline = (app.consultation_mode || '').toLowerCase().includes('online');
    const location = isOnline ? 'Online Video Consultation (Google Meet / WhatsApp)' : (doctorData.address || 'Lunawada, Mahisagar, Gujarat 389230');
    const summary = `Ayurvedic Consultation - Dr. Apkesha Patel (${app.id})`;
    const desc = `Consultation Ref: ${app.id}\\nMode: ${app.consultation_mode}\\nSlot: ${app.time_slot} IST\\nClinic Desk: +91 83476 75394`;
    const ics = [
      'BEGIN:VCALENDAR',
      'VERSION:2.0',
      'PRODID:-//Ayurveda Apeksha//Consultation//EN',
      'BEGIN:VEVENT',
      `UID:${app.id}@ayurvedaapeksha`,
      `DTSTAMP:${fmt(new Date())}`,
      `DTSTART:${fmt(startUtc)}`,
      `DTEND:${fmt(endUtc)}`,
      `SUMMARY:${summary}`,
      `LOCATION:${location}`,
      `DESCRIPTION:${desc}`,
      'END:VEVENT',
      'END:VCALENDAR'
    ].join('\r\n');
    const blob = new Blob([ics], { type: 'text/calendar;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `Consultation_${app.id}.ics`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch (err) {
    showGlobalToast('Could not generate calendar file.', true);
  }
}

function renderRequestSubmittedScreen(app, payAtClinic = false) {
  window._lastCalendarAppointment = app;
  const { modal, details } = ensureBookingSuccessModal();
  if (!modal || !details) return;

  const header = modal.querySelector('.text-center.pb-2');
  if (header) {
    header.innerHTML = `
      <div class="w-12 h-12 rounded-full bg-[#EEF3ED] text-[#174C3C] flex items-center justify-center mx-auto mb-2 border border-[#A8BFA5] check-pop-badge">
        <svg class="w-6 h-6 svg-check-draw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M5 13l4 4L19 7" />
        </svg>
      </div>
      <span class="inline-block px-3 py-0.5 rounded-full text-[10px] font-bold uppercase bg-blue-50 text-blue-800 border border-blue-200 mb-1">
        ${payAtClinic ? 'Clinic Visit Booked • Pay at Reception' : 'Request Submitted • Pending Confirmation'}
      </span>
      <h3 class="font-serif text-xl sm:text-2xl font-bold text-[#23302A]">Booking Received</h3>
    `;
  }

  const waMsg = encodeURIComponent(`Namaste Dr. Apkesha Patel, I have booked an appointment (Ref: ${app.id}) for ${app.appointment_date} (${app.time_slot}) - ${app.consultation_mode}.`);
  const invoiceUrl = `/api/payments/${encodeURIComponent(app.id)}/invoice?phone=${encodeURIComponent(app.phone || '')}`;
  details.innerHTML = `
    <div class="space-y-4 text-xs">
      <div class="p-4 rounded-2xl bg-[#FAF8F1] border border-[#EDE5D5] space-y-2">
        <div class="flex justify-between"><span class="text-stone-500">Reference ID:</span><strong class="font-mono text-[#174C3C]">${escapeHtml(app.id)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Patient:</span><strong>${escapeHtml(app.patient_name)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Date &amp; Time:</span><strong>${escapeHtml(app.appointment_date)} (${escapeHtml(app.time_slot)})</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Consultation Type:</span><span>${escapeHtml(app.consultation_mode)}</span></div>
        <div class="flex justify-between"><span class="text-stone-500">Payment Status:</span><strong>${payAtClinic ? `Pay ₹${app.fee} at Clinic` : escapeHtml(app.payment_status)}</strong></div>
      </div>
      <div class="space-y-2">
        <button type="button" onclick="downloadAppointmentIcs()"
          class="w-full py-2.5 px-4 rounded-xl bg-white hover:bg-[#FAF8F2] text-[#174C3C] border border-[#174C3C]/25 font-semibold flex items-center justify-center gap-2 transition-colors">
          <i data-lucide="calendar-plus" class="w-4 h-4 text-[#C85A0A]"></i>
          <span>Add to Calendar (.ics)</span>
        </button>
        <a href="${invoiceUrl}" target="_blank"
          class="w-full py-2.5 px-4 rounded-xl bg-white hover:bg-[#FAF8F2] text-[#174C3C] border border-[#174C3C]/25 font-semibold flex items-center justify-center gap-2 transition-colors">
          <i data-lucide="file-text" class="w-4 h-4 text-[#C85A0A]"></i>
          <span>View / Print Booking Slip</span>
        </a>
        <a href="https://wa.me/${doctorData.whatsapp}?text=${waMsg}" target="_blank" rel="noopener noreferrer"
          class="w-full py-3 px-4 rounded-xl bg-[#164E3B] hover:bg-[#123B2F] text-[#FAF8F2] font-semibold flex items-center justify-center gap-2 transition-colors">
          <svg class="w-4 h-4 text-white flex-shrink-0" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 2C6.508 2 2.022 6.486 2.022 12.008c0 1.763.46 3.485 1.335 5.002L2 22l5.107-1.339a9.974 9.974 0 0 0 4.924 1.298h.004c5.522 0 10.008-4.486 10.009-10.008C22.044 6.486 17.554 2 12.031 2zm5.814 14.218c-.245.69-1.416 1.318-1.958 1.396-.505.073-1.147.104-1.85-.118-.426-.135-.974-.316-1.678-.62-2.952-1.274-4.88-4.253-5.027-4.45-.148-.196-1.201-1.596-1.201-3.045 0-1.45.76-2.164 1.028-2.46.27-.295.588-.369.784-.369.196 0 .392.002.563.01.181.008.423-.069.662.504.245.589.832 2.038.905 2.185.074.148.123.32.025.517-.098.196-.147.32-.294.491-.147.172-.309.383-.441.514-.147.148-.3.309-.129.604.172.295.764 1.26 1.64 2.04 1.126 1.003 2.075 1.314 2.37 1.462.294.147.466.122.637-.074.172-.197.736-.859.932-1.154.196-.295.392-.246.662-.148.27.099 1.714.809 2.008.957.294.147.49.221.564.344.073.123.073.713-.172 1.403z"/></svg>
          <span>Send Prior Reports / Ref on WhatsApp</span>
        </a>
        <button onclick="closeBookingModal()" class="w-full py-2.5 rounded-xl bg-stone-100 hover:bg-stone-200 text-stone-700 font-semibold">Close</button>
      </div>
    </div>
  `;
  modal.classList.remove('hidden');
  initLucideIcons();
}

function renderPaymentSuccessScreen(app, payment, emailStatus = null) {
  window._lastCalendarAppointment = app;
  const { modal, details } = ensureBookingSuccessModal();
  if (!modal || !details) return;

  const header = modal.querySelector('.text-center.pb-2');
  if (header) {
    header.innerHTML = `
      <div class="w-12 h-12 rounded-full bg-emerald-100 text-emerald-800 flex items-center justify-center mx-auto mb-2 border border-emerald-300 check-pop-badge">
        <svg class="w-6 h-6 svg-check-draw" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M5 13l4 4L19 7" />
        </svg>
      </div>
      <span class="inline-block px-3 py-0.5 rounded-full text-[10px] font-bold uppercase bg-emerald-100 text-emerald-800 border border-emerald-300 mb-1">
        Payment Verified &amp; Confirmed
      </span>
      <h3 class="font-serif text-xl sm:text-2xl font-bold text-[#23302A]">Appointment Confirmed</h3>
    `;
  }

  const isOnline = (app.consultation_mode || '').toLowerCase().includes('online');
  const txnId = (payment && (payment.payment_id || payment.transaction_ref)) || app.transaction_id || '';
  const pdfUrl = `/api/payments/${encodeURIComponent(app.id)}/receipt.pdf?phone=${encodeURIComponent(app.phone || '')}`;
  const invoiceUrl = `/api/payments/${encodeURIComponent(app.id)}/invoice?phone=${encodeURIComponent(app.phone || '')}`;
  const waMsg = encodeURIComponent(`Namaste Dr. Apkesha Patel, my consultation is confirmed (Ref: ${app.id}) for ${app.appointment_date} (${app.time_slot}).`);
  const emailBanner = (app.email && emailStatus && emailStatus.patient_sent)
    ? `<div class="p-2.5 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-900 font-medium">Confirmation &amp; PDF receipt sent to <strong>${escapeHtml(app.email)}</strong>.</div>`
    : '';

  details.innerHTML = `
    <div class="space-y-4 text-xs">
      <div class="p-4 rounded-2xl bg-[#FAF8F1] border border-[#EDE5D5] space-y-2">
        <div class="flex justify-between"><span class="text-stone-500">Reference ID:</span><strong class="font-mono text-[#174C3C]">${escapeHtml(app.id)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Transaction ID:</span><span class="font-mono">${escapeHtml(txnId)}</span></div>
        <div class="flex justify-between"><span class="text-stone-500">Patient:</span><strong>${escapeHtml(app.patient_name)}</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Mode:</span><span>${escapeHtml(app.consultation_mode)}</span></div>
        <div class="flex justify-between"><span class="text-stone-500">Date &amp; Slot:</span><strong>${escapeHtml(app.appointment_date)} (${escapeHtml(app.time_slot)})</strong></div>
        <div class="flex justify-between"><span class="text-stone-500">Amount Paid:</span><strong class="text-[#174C3C]">₹${parseFloat(app.fee).toFixed(2)}</strong></div>
      </div>
      ${emailBanner}

      <div class="p-3 rounded-xl bg-white border border-stone-200 text-stone-600 leading-relaxed">
        ${isOnline
          ? `Online video link (Google Meet / WhatsApp) will be shared to ${escapeHtml(app.phone)} 15 minutes before your slot.`
          : `Please arrive 10 minutes early at our Lunawada clinic: ${escapeHtml(doctorData.address)}.`}
      </div>

      <div class="space-y-2">
        <a href="${pdfUrl}" target="_blank" download="Receipt_${escapeHtml(app.id)}.pdf"
          class="w-full py-3 px-4 rounded-xl bg-[#174C3C] hover:bg-[#0f3529] text-white font-semibold flex items-center justify-center gap-2">
          <i data-lucide="download" class="w-4 h-4 text-white"></i>
          <span>Download Official PDF Receipt</span>
        </a>
        <a href="${invoiceUrl}" target="_blank"
          class="w-full py-2.5 px-4 rounded-xl bg-white hover:bg-[#FAF8F2] text-[#174C3C] border border-[#174C3C]/25 font-semibold flex items-center justify-center gap-2 transition-colors">
          <i data-lucide="file-text" class="w-4 h-4 text-[#C85A0A]"></i>
          <span>View Printable Receipt</span>
        </a>
        <button type="button" onclick="downloadAppointmentIcs()"
          class="w-full py-2.5 px-4 rounded-xl bg-white hover:bg-[#FAF8F2] text-[#174C3C] border border-[#174C3C]/25 font-semibold flex items-center justify-center gap-2 transition-colors">
          <i data-lucide="calendar-plus" class="w-4 h-4 text-[#C85A0A]"></i>
          <span>Add to Calendar (.ics)</span>
        </a>
        <a href="https://wa.me/${doctorData.whatsapp}?text=${waMsg}" target="_blank" rel="noopener noreferrer"
          class="w-full py-2.5 px-4 rounded-xl bg-[#FAF8F2] hover:bg-[#E7EFE7] text-[#164E3B] border border-[#164E3B]/20 font-semibold flex items-center justify-center gap-2 transition-colors">
          <svg class="w-4 h-4 text-[#16A34A] flex-shrink-0" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 2C6.508 2 2.022 6.486 2.022 12.008c0 1.763.46 3.485 1.335 5.002L2 22l5.107-1.339a9.974 9.974 0 0 0 4.924 1.298h.004c5.522 0 10.008-4.486 10.009-10.008C22.044 6.486 17.554 2 12.031 2zm5.814 14.218c-.245.69-1.416 1.318-1.958 1.396-.505.073-1.147.104-1.85-.118-.426-.135-.974-.316-1.678-.62-2.952-1.274-4.88-4.253-5.027-4.45-.148-.196-1.201-1.596-1.201-3.045 0-1.45.76-2.164 1.028-2.46.27-.295.588-.369.784-.369.196 0 .392.002.563.01.181.008.423-.069.662.504.245.589.832 2.038.905 2.185.074.148.123.32.025.517-.098.196-.147.32-.294.491-.147.172-.309.383-.441.514-.147.148-.3.309-.129.604.172.295.764 1.26 1.64 2.04 1.126 1.003 2.075 1.314 2.37 1.462.294.147.466.122.637-.074.172-.197.736-.859.932-1.154.196-.295.392-.246.662-.148.27.099 1.714.809 2.008.957.294.147.49.221.564.344.073.123.073.713-.172 1.403z"/></svg>
          <span>Share Prior Reports on WhatsApp</span>
        </a>
        <button onclick="closeBookingModal()" class="w-full py-2.5 rounded-xl bg-stone-100 hover:bg-stone-200 text-stone-700 font-semibold">Close</button>
      </div>
    </div>
  `;
  modal.classList.remove('hidden');
  initLucideIcons();
}

function closeBookingModal() {
  document.getElementById('bookingSuccessModal')?.classList.add('hidden');
}

// ============================================================
// MY BOOKINGS MODAL (SECURE SELF-LOOKUP)
// ============================================================
async function lookupPatientBooking() {
  const refInput = document.getElementById('lookupBookingId');
  const phoneInput = document.getElementById('lookupBookingPhone');
  const statusEl = document.getElementById('lookupBookingStatus');
  if (!refInput || !phoneInput || !statusEl) return;

  const refId = refInput.value.trim().toUpperCase();
  const validDigits = normalizePhoneInput(phoneInput.value.trim());
  if (!refId || !validDigits) {
    statusEl.textContent = 'Enter both your Reference ID (e.g. AP-123456) and 10-digit mobile number.';
    statusEl.className = 'text-[11px] text-red-700 font-medium';
    statusEl.classList.remove('hidden');
    return;
  }

  statusEl.textContent = 'Looking up booking...';
  statusEl.className = 'text-[11px] text-stone-600';
  statusEl.classList.remove('hidden');

  try {
    const res = await fetch(`/api/appointments/${encodeURIComponent(refId)}?phone=${encodeURIComponent('+91 ' + validDigits)}`);
    const data = await res.json();
    if (!res.ok || !data.success || !data.appointment) {
      throw new Error(data.error || 'Booking not found for that Reference ID & mobile number.');
    }
    const found = data.appointment;
    appointments = [found, ...appointments.filter(a => a.id !== found.id)];
    saveAppointments();
    statusEl.classList.add('hidden');
    renderMyBookingsList();
  } catch (err) {
    statusEl.textContent = err.message || 'Booking lookup failed.';
    statusEl.className = 'text-[11px] text-red-700 font-medium';
  }
}

function renderMyBookingsList() {
  const list = document.getElementById('myBookingsList');
  if (!list) return;

  const lookupBox = `
    <div class="p-4 rounded-2xl bg-[#FAF8F2] border border-[#EAE3D3] space-y-2.5 text-xs">
      <div class="font-sans font-bold text-sm text-[#26312B]">Find Booking &amp; Receipt from Another Device</div>
      <div class="grid grid-cols-1 sm:grid-cols-12 gap-2 items-center">
        <input type="text" id="lookupBookingId" placeholder="Ref ID (e.g. AP-123456)" class="sm:col-span-5 w-full px-3 py-2 rounded-xl border border-stone-300 bg-white text-xs font-mono focus:ring-2 focus:ring-[#164E3B] focus:outline-none">
        <input type="tel" id="lookupBookingPhone" placeholder="10-digit mobile" class="sm:col-span-4 w-full px-3 py-2 rounded-xl border border-stone-300 bg-white text-xs focus:ring-2 focus:ring-[#164E3B] focus:outline-none">
        <button type="button" onclick="lookupPatientBooking()" class="sm:col-span-3 w-full px-3.5 py-2 rounded-xl bg-[#164E3B] hover:bg-[#123B2F] text-white font-semibold text-xs whitespace-nowrap transition-colors">
          Find Booking
        </button>
      </div>
      <div id="lookupBookingStatus" class="hidden"></div>
    </div>
  `;

  if (!appointments.length) {
    list.innerHTML = lookupBox + `
      <div class="text-center py-6 space-y-2 text-stone-500">
        <i data-lucide="calendar-x" class="w-9 h-9 mx-auto text-stone-400"></i>
        <p class="text-xs font-medium">No bookings recorded in this browser yet.</p>
      </div>
    `;
  } else {
    list.innerHTML = lookupBox + appointments.map(a => {
      if (a && a.id) window._bookingRegistry[a.id] = a;
      const psl = (a.payment_status || '').toLowerCase();
      const stl = (a.status || '').toLowerCase();
      const isPaid = ['successful', 'paid', 'success'].includes(psl) && ['confirmed', 'completed'].includes(stl);
      const isClinic = psl === 'pay_at_clinic' || psl.includes('clinic');
      const isRefunded = stl.includes('refund') || psl.includes('refund');
      const isFailed = stl.includes('fail') || stl.includes('cancel') || psl === 'failed';
      const pdfUrl = `/api/payments/${encodeURIComponent(a.id)}/receipt.pdf?phone=${encodeURIComponent(a.phone || '')}`;
      const invoiceUrl = `/api/payments/${encodeURIComponent(a.id)}/invoice?phone=${encodeURIComponent(a.phone || '')}`;

      let badge = '<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-100 text-amber-800">Pending Payment</span>';
      if (isPaid) badge = '<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-100 text-emerald-800">Confirmed • Paid</span>';
      else if (isClinic) badge = '<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-100 text-blue-800">Pay at Clinic</span>';
      else if (isRefunded) badge = '<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-purple-100 text-purple-800">Refunded</span>';
      else if (isFailed) badge = `<span class="px-2 py-0.5 rounded-full text-[10px] font-bold bg-red-100 text-red-800">${escapeHtml(a.status)}</span>`;

      return `
        <div class="p-4 rounded-2xl border border-[#EDE5D5] bg-[#FAF8F1] space-y-2 text-xs">
          <div class="flex items-center justify-between">
            <span class="font-mono font-bold text-[#174C3C]">${escapeHtml(a.id)}</span>
            ${badge}
          </div>
          <div class="text-stone-700">
            <strong>${escapeHtml(a.patient_name)}</strong> • ${escapeHtml(a.consultation_mode)}<br>
            <span>${escapeHtml(a.appointment_date)} (${escapeHtml(a.time_slot)})</span> • <strong>₹${parseFloat(a.fee || 0).toFixed(0)}</strong>
          </div>
          <div class="pt-2 border-t border-[#EDE5D5] flex flex-wrap items-center justify-between gap-2">
            ${isPaid
              ? `<div class="flex flex-wrap items-center gap-1.5"><a href="${pdfUrl}" target="_blank" download="Receipt_${escapeHtml(a.id)}.pdf" class="px-3 py-1.5 rounded-lg bg-[#174C3C] text-white font-semibold text-[11px] inline-flex items-center gap-1"><i data-lucide="download" class="w-3 h-3"></i> Receipt PDF</a><a href="${invoiceUrl}" target="_blank" class="px-2.5 py-1.5 rounded-lg border border-[#174C3C]/30 bg-white text-[#174C3C] font-semibold text-[11px]">Invoice</a></div>`
              : (isClinic
                ? `<a href="${invoiceUrl}" target="_blank" class="px-3 py-1.5 rounded-lg border border-[#174C3C]/30 bg-white text-[#174C3C] font-semibold text-[11px] inline-flex items-center gap-1"><i data-lucide="file-text" class="w-3 h-3"></i> Booking Slip</a>`
                : (!isRefunded
                  ? `<button onclick="retryCheckoutById('${escapeHtml(a.id)}')" class="px-3 py-1.5 rounded-lg bg-[#164E3B] hover:bg-[#123B2F] text-white font-semibold text-[11px] transition-colors">Complete / Retry Payment</button>`
                  : '<span></span>'))}
            <a href="https://wa.me/${doctorData.whatsapp}?text=${encodeURIComponent('Hello Dr. Apkesha, checking appointment ' + a.id)}" target="_blank" rel="noopener noreferrer" class="text-[#174C3C] font-semibold hover:underline inline-flex items-center gap-1.5"><svg class="w-3.5 h-3.5 text-[#16A34A] flex-shrink-0" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 2C6.508 2 2.022 6.486 2.022 12.008c0 1.763.46 3.485 1.335 5.002L2 22l5.107-1.339a9.974 9.974 0 0 0 4.924 1.298h.004c5.522 0 10.008-4.486 10.009-10.008C22.044 6.486 17.554 2 12.031 2zm5.814 14.218c-.245.69-1.416 1.318-1.958 1.396-.505.073-1.147.104-1.85-.118-.426-.135-.974-.316-1.678-.62-2.952-1.274-4.88-4.253-5.027-4.45-.148-.196-1.201-1.596-1.201-3.045 0-1.45.76-2.164 1.028-2.46.27-.295.588-.369.784-.369.196 0 .392.002.563.01.181.008.423-.069.662.504.245.589.832 2.038.905 2.185.074.148.123.32.025.517-.098.196-.147.32-.294.491-.147.172-.309.383-.441.514-.147.148-.3.309-.129.604.172.295.764 1.26 1.64 2.04 1.126 1.003 2.075 1.314 2.37 1.462.294.147.466.122.637-.074.172-.197.736-.859.932-1.154.196-.295.392-.246.662-.148.27.099 1.714.809 2.008.957.294.147.49.221.564.344.073.123.073.713-.172 1.403z"/></svg><span>WhatsApp Desk</span></a>
          </div>
        </div>
      `;
    }).join('');
  }
  initLucideIcons();
}

async function openMyBookingsModal() {
  const modal = document.getElementById('myBookingsModal');
  const list = document.getElementById('myBookingsList');
  if (!modal || !list) return;

  list.innerHTML = `<div class="p-6 text-center text-xs text-stone-500">Syncing your bookings...</div>`;
  modal.classList.remove('hidden');

  if (appointments.length > 0) {
    await Promise.all(appointments.map(async (a) => {
      if (!a.id || !a.phone) return;
      try {
        const res = await fetch(`/api/appointments/${encodeURIComponent(a.id)}?phone=${encodeURIComponent(a.phone)}`);
        const data = await res.json();
        if (res.ok && data.success && data.appointment) Object.assign(a, data.appointment);
      } catch (_) {}
    }));
    saveAppointments();
  }

  renderMyBookingsList();
}

function closeMyBookingsModal() {
  document.getElementById('myBookingsModal')?.classList.add('hidden');
}

function openDoctorStoryModal() {
  document.getElementById('doctorStoryModal')?.classList.remove('hidden');
  initLucideIcons();
}
function closeDoctorStoryModal() {
  document.getElementById('doctorStoryModal')?.classList.add('hidden');
}
function openMedicalDisclaimerModal() {
  document.getElementById('medicalDisclaimerModal')?.classList.remove('hidden');
  initLucideIcons();
}
function closeMedicalDisclaimerModal() {
  document.getElementById('medicalDisclaimerModal')?.classList.add('hidden');
}
function openPrivacyPolicyModal() {
  document.getElementById('privacyPolicyModal')?.classList.remove('hidden');
  initLucideIcons();
}
function closePrivacyPolicyModal() {
  document.getElementById('privacyPolicyModal')?.classList.add('hidden');
}

function openCertificateModal(certId) {
  const cert = CERTIFICATES_DATA.find(c => c.id === certId);
  const modal = document.getElementById('certificatePreviewModal');
  const body = document.getElementById('certificatePreviewBody');
  if (!cert || !modal || !body) return;

  const badge = cert.badge[currentLang] || cert.badge.en;
  const title = cert.title[currentLang] || cert.title.en;
  const issuer = cert.issuer[currentLang] || cert.issuer.en;
  const date = cert.date[currentLang] || cert.date.en;
  const note = cert.note[currentLang] || cert.note.en;

  body.innerHTML = `
    <div class="space-y-4">
      <div class="flex items-center gap-3">
        <div class="w-12 h-12 rounded-2xl bg-[#E7EFE7] text-[#164E3B] flex items-center justify-center flex-shrink-0">
          <i data-lucide="${cert.icon}" class="w-6 h-6"></i>
        </div>
        <div>
          <span class="inline-block text-[13px] font-semibold px-2.5 py-0.5 rounded-full bg-[#FFF3E7] text-[#C85A0A] border border-[#E8B58B]">${escapeHtml(badge)}</span>
          <h3 class="text-xl font-bold text-[#26312B] mt-1">${escapeHtml(title)}</h3>
        </div>
      </div>
      <div class="p-6 rounded-2xl bg-[#FAF8F2] border-2 border-dashed border-[#B89B62]/60 text-center space-y-3">
        <i data-lucide="file-check-2" class="w-12 h-12 text-[#164E3B] mx-auto"></i>
        <p class="text-base font-semibold text-[#26312B]">${escapeHtml(issuer)}</p>
        <p class="text-sm font-medium text-[#C85A0A]">${escapeHtml(date)}</p>
        <p class="text-sm text-[#36443D] leading-relaxed max-w-md mx-auto">${escapeHtml(note)}</p>
      </div>
    </div>
  `;
  modal.classList.remove('hidden');
  initLucideIcons();
}

function closeCertificateModal() {
  document.getElementById('certificatePreviewModal')?.classList.add('hidden');
}

// ============================================================
// CLINICAL PREPARATION TOOLS (PRAKRITI, SYMPTOMS, DINACHARYA)
// ============================================================
function initClinicalTools() {
  renderPrakritiQuiz();
  renderDinacharyaSchedule(document.getElementById('wakeTimeSelect')?.value || 6);
  renderSymptomChecker();
}

let prakritiStep = 0;
let prakritiAnswers = { vata: 0, pitta: 0, kapha: 0 };

const PRAKRITI_QUESTIONS = [
  {
    q: { en: "Your natural body frame and bone structure:", gu: "તમારો કુદરતી શારીરિક બાંધો:", hi: "आपकी स्वाभाविक शारीरिक बनावट:" },
    options: [
      { text: { en: "Slim, light frame, prominent joints", gu: "પાતળો, હળવો બાંધો, સાંધા ઉપસેલા", hi: "दुबला, हल्का शरीर, उभरे हुए जोड़" }, dosha: "vata" },
      { text: { en: "Medium build, well-proportioned", gu: "મધ્યમ અને સુડોળ બાંધો", hi: "मध्यम और सुडौल शरीर" }, dosha: "pitta" },
      { text: { en: "Broad, solid frame, tendency to gain weight", gu: "મજબૂત અને ભારે બાંધો", hi: "चौड़ा, भारी और मजबूत शरीर" }, dosha: "kapha" }
    ]
  },
  {
    q: { en: "Your digestive power and appetite (Agni):", gu: "તમારી ભૂખ અને પાચન શક્તિ (અગ્નિ):", hi: "आपकी भूख और पाचन शक्ति (अग्नि):" },
    options: [
      { text: { en: "Irregular, variable; prone to gas and bloating", gu: "અનિયમિત ભૂખ, ગેસ અને પેટ ફૂલવાની પ્રકૃતિ", hi: "अनियमित भूख, गैस और पेट फूलने की प्रवृत्ति" }, dosha: "vata" },
      { text: { en: "Strong, sharp; prone to acidity if meals are delayed", gu: "તીવ્ર ભૂખ, જમવામાં મોડું થાય તો એસિડિટી", hi: "तीव्र भूख, भोजन में देरी पर एसिडिटी" }, dosha: "pitta" },
      { text: { en: "Slow, steady; can skip a meal comfortably", gu: "ધીમી પણ સ્થિર ભૂખ", hi: "धीमी और स्थिर भूख" }, dosha: "kapha" }
    ]
  },
  {
    q: { en: "Your natural sleep pattern:", gu: "તમારી ઊંઘની પ્રકૃતિ:", hi: "आपकी नींद का स्वभाव:" },
    options: [
      { text: { en: "Light, easily awakened by small noises", gu: "હળવી ઊંઘ, અવાજથી તરત જાગી જવાય", hi: "हल्की नींद, जरा से शोर से खुल जाना" }, dosha: "vata" },
      { text: { en: "Moderate, 6–7 hours, wake up alert", gu: "મધ્યમ, ૬-૭ કલાકની ઊંઘ", hi: "मध्यम, ६-७ घंटे की नींद" }, dosha: "pitta" },
      { text: { en: "Deep, heavy; prefer longer sleep", gu: "ગાઢ અને લાંબી ઊંઘ", hi: "गहरी और लंबी नींद" }, dosha: "kapha" }
    ]
  },
  {
    q: { en: "Your typical reaction to stress:", gu: "તણાવ વખતે તમારી પ્રતિક્રિયા:", hi: "तनाव की स्थिति में आपकी प्रतिक्रिया:" },
    options: [
      { text: { en: "Worry, racing thoughts, restlessness", gu: "ચિંતા, અશાંતિ, વધુ વિચારો", hi: "चिंता, घबराहट, विचारों की अधिकता" }, dosha: "vata" },
      { text: { en: "Irritability, impatience, sharpness", gu: "ચીડચીડાપણું, અધીરાઈ, ગુસ્સો", hi: "चिड़चिड़ापन, अधीरता, क्रोध" }, dosha: "pitta" },
      { text: { en: "Withdrawal, calm resistance, sluggishness", gu: "શાંત રહેવું, આળસ આવવી", hi: "शांत रहना, काम टालना, आलस्य" }, dosha: "kapha" }
    ]
  }
];

function renderPrakritiQuiz() {
  const container = document.getElementById('prakritiQuizCard');
  if (!container) return;

  if (prakritiStep >= PRAKRITI_QUESTIONS.length) {
    let dominant = 'vata';
    if (prakritiAnswers.pitta >= prakritiAnswers.vata && prakritiAnswers.pitta >= prakritiAnswers.kapha) dominant = 'pitta';
    if (prakritiAnswers.kapha >= prakritiAnswers.vata && prakritiAnswers.kapha >= prakritiAnswers.pitta) dominant = 'kapha';

    window.lastAssessmentData = { type: 'prakriti', dominant, answers: prakritiAnswers };
    try { localStorage.setItem('ayurveda_last_prakriti', dominant); } catch (e) {}
    const doshaInfo = {
      vata: { name: "Vata Dominant (Air & Ether)", desc: "Warm, grounding, freshly cooked meals with sesame oil, ghee, cumin, and ginger help balance Vata." },
      pitta: { name: "Pitta Dominant (Fire & Water)", desc: "Cooling, soothing foods with coriander, fennel, sweet seasonal fruits, and greens help balance Pitta." },
      kapha: { name: "Kapha Dominant (Earth & Water)", desc: "Light, warm, gently spiced foods with ginger, black pepper, and regular morning movement help balance Kapha." }
    };
    const res = doshaInfo[dominant];

    container.innerHTML = `
      <div class="space-y-4 text-center">
        <span class="text-xs font-bold uppercase tracking-wider text-[#174C3C]">Evaluated Tendency</span>
        <h4 class="font-sans text-2xl font-bold text-[#23302A]">${res.name}</h4>
        <p class="text-xs sm:text-sm text-stone-600 max-w-lg mx-auto">${res.desc}</p>
        <div class="flex flex-wrap justify-center gap-3 pt-2">
          <button onclick="resetPrakritiQuiz()" class="px-4 py-2 rounded-xl border border-stone-300 text-sm font-semibold text-[#26312B] hover:bg-white">Retake Quiz</button>
          <a href="/book-appointment?prakriti=${encodeURIComponent(dominant)}" class="px-5 py-2.5 rounded-xl bg-[#C85A0A] hover:bg-[#A94708] text-white text-sm font-semibold transition-colors">Discuss with Dr. Apkesha</a>
        </div>
      </div>
    `;
    return;
  }

  const qObj = PRAKRITI_QUESTIONS[prakritiStep];
  container.innerHTML = `
    <div class="space-y-4">
      <div class="flex justify-between text-xs text-stone-500 font-semibold border-b border-stone-200/70 pb-2.5">
        <span>Question ${prakritiStep + 1} of ${PRAKRITI_QUESTIONS.length}</span>
        <span>Prakriti Self-Check</span>
      </div>
      <h4 class="font-sans text-lg font-semibold text-[#23302A]">${escapeHtml(qObj.q[currentLang] || qObj.q.en)}</h4>
      <div class="space-y-2.5">
        ${qObj.options.map(opt => `
          <button onclick="answerPrakriti('${opt.dosha}')" class="w-full p-3.5 rounded-xl border border-stone-200 bg-white hover:border-[#174C3C] text-left text-xs sm:text-sm font-medium text-[#23302A] flex items-center justify-between">
            <span>${escapeHtml(opt.text[currentLang] || opt.text.en)}</span>
            <i data-lucide="chevron-right" class="w-4 h-4 text-[#46544D] flex-shrink-0"></i>
          </button>
        `).join('')}
      </div>
    </div>
  `;
  initLucideIcons();
}

function answerPrakriti(dosha) {
  prakritiAnswers[dosha] = (prakritiAnswers[dosha] || 0) + 1;
  prakritiStep++;
  renderPrakritiQuiz();
}
function resetPrakritiQuiz() {
  prakritiStep = 0;
  prakritiAnswers = { vata: 0, pitta: 0, kapha: 0 };
  renderPrakritiQuiz();
}

function renderDinacharyaSchedule(wakeHour) {
  const container = document.getElementById('dinacharyaContainer');
  if (!container) return;
  const wake = parseInt(wakeHour, 10) || 6;
  const routine = [
    { time: `${wake}:00 AM`, title: 'Ushapana (Warm Water)', desc: '1–2 glasses of warm water to awaken digestion.' },
    { time: `${wake + 1}:00 AM`, title: 'Tongue Scraping & Oral Care', desc: 'Gentle copper/steel tongue scraping to clear Ama.' },
    { time: `${wake + 2}:00 AM`, title: 'Abhyanga & Movement', desc: 'Warm oil massage followed by light stretching or Pranayama.' },
    { time: '12:30 PM – 01:30 PM', title: 'Main Midday Meal', desc: 'Nourishing balanced meal when digestive fire peaks.' },
    { time: '07:30 PM – 08:30 PM', title: 'Light Evening Supper', desc: 'Warm, easily digestible food 2.5 hours before bed.' },
    { time: '10:00 PM', title: 'Restful Sleep', desc: 'Screen-free wind-down for nocturnal restoration.' }
  ];
  container.innerHTML = routine.map(item => `
    <div class="p-4 rounded-2xl border border-[#EDE5D5] bg-white space-y-1">
      <div class="text-xs font-bold text-[#174C3C]">${item.time}</div>
      <div class="font-semibold text-sm text-[#23302A]">${item.title}</div>
      <p class="text-xs text-stone-600">${item.desc}</p>
    </div>
  `).join('');
}

const SYMPTOMS_LIST = [
  { id: "s1", label: "Chronic Acidity & Heartburn", dosha: "pitta" },
  { id: "s2", label: "Joint Stiffness & Knee Discomfort", dosha: "vata" },
  { id: "s3", label: "Bloating & Irregular Bowel Habits", dosha: "vata" },
  { id: "s4", label: "Heavy Sleep & Sluggish Mornings", dosha: "kapha" },
  { id: "s5", label: "Excess Heat & Skin Breakouts", dosha: "pitta" },
  { id: "s6", label: "Menstrual Irregularities", dosha: "vata" }
];
const selectedSymptoms = new Set();

function renderSymptomChecker() {
  const container = document.getElementById('symptomChipsContainer');
  if (!container) return;
  container.innerHTML = SYMPTOMS_LIST.map(s => {
    const active = selectedSymptoms.has(s.id);
    return `
      <button onclick="toggleSymptom('${s.id}')" class="p-3 rounded-xl border text-left text-xs font-semibold flex items-center justify-between ${
        active ? 'bg-[#174C3C] text-white border-[#174C3C]' : 'bg-white text-stone-700 border-stone-200 hover:border-[#174C3C]'
      }">
        <span>${s.label}</span>
        <i data-lucide="${active ? 'check' : 'plus'}" class="w-4 h-4"></i>
      </button>
    `;
  }).join('');
  updateSymptomResult();
  initLucideIcons();
}

function toggleSymptom(id) {
  if (selectedSymptoms.has(id)) selectedSymptoms.delete(id);
  else selectedSymptoms.add(id);
  renderSymptomChecker();
}

function updateSymptomResult() {
  const el = document.getElementById('symptomTriageResult');
  if (!el) return;
  if (!selectedSymptoms.size) {
    el.innerHTML = `<p class="text-xs text-stone-500 text-center py-2">Select symptoms above for a preliminary Dosha indication.</p>`;
    return;
  }
  const tally = { vata: 0, pitta: 0, kapha: 0 };
  selectedSymptoms.forEach(id => {
    const found = SYMPTOMS_LIST.find(s => s.id === id);
    if (found) tally[found.dosha]++;
  });
  let top = 'Vata';
  if (tally.pitta >= tally.vata && tally.pitta >= tally.kapha) top = 'Pitta';
  if (tally.kapha >= tally.vata && tally.kapha >= tally.pitta) top = 'Kapha';

  el.innerHTML = `
    <div class="p-4 rounded-2xl bg-white border border-[#EDE5D5] text-xs space-y-2">
      <div class="flex items-center justify-between">
        <strong class="text-[#174C3C]">Preliminary Indication</strong>
        <span class="px-2.5 py-0.5 rounded-full bg-[#EEF3ED] text-[#174C3C] font-bold">Probable ${top} Imbalance</span>
      </div>
      <p class="text-stone-600">For an accurate diagnosis and personalised herbal/diet plan, consult Dr. Apkesha Patel.</p>
    </div>
  `;
}

// ============================================================
// UI HELPERS
// ============================================================
function escapeHtml(str) {
  if (str === null || str === undefined) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

function showToast(msg, isError = false) {
  const toast = document.getElementById('globalToast');
  if (!toast) return;
  toast.style.background = isError ? '#991B1B' : '#174C3C';
  toast.innerHTML = `
    <i data-lucide="${isError ? 'alert-circle' : 'info'}" class="w-4 h-4 text-white flex-shrink-0"></i>
    <span>${escapeHtml(msg)}</span>
  `;
  toast.classList.remove('hidden', 'opacity-0');
  toast.classList.add('opacity-100');
  initLucideIcons();
  setTimeout(() => {
    toast.classList.remove('opacity-100');
    toast.classList.add('opacity-0');
    setTimeout(() => toast.classList.add('hidden'), 300);
  }, 4200);
}

function initLucideIcons() {
  if (window.lucide && typeof window.lucide.createIcons === 'function') {
    window.lucide.createIcons();
  }
}

function toggleMobileMenu() {
  document.getElementById('mobileMenuDrawer')?.classList.toggle('hidden');
}

function updateLiveBookingPreview() {
  const revCard = document.getElementById('bookingReviewCard');
  if (!revCard) return;

  const mode = document.querySelector('input[name="consultationMode"]:checked')?.value || 'online';
  const fee = mode === 'online' ? doctorData.onlineFee : doctorData.inClinicFee;
  const modeText = mode === 'online'
    ? t('formModeOnline', 'Online Video Consultation')
    : t('formModeOffline', 'In-Person Clinic Visit (Lunawada)');
  const dateVal = document.getElementById('appointmentDate')?.value || '';
  const slotVal = document.querySelector('input[name="timeSlot"]:checked')?.value || '';
  const nameVal = document.getElementById('patientName')?.value.trim() || '';
  const ageVal = document.getElementById('patientAge')?.value.trim() || '';
  const sexVal = document.getElementById('patientSex')?.value.trim() || '';
  const phoneVal = document.getElementById('patientPhone')?.value.trim() || '';
  const addressVal = document.getElementById('patientAddress')?.value.trim() || '';
  const langVal = document.getElementById('patientLang')?.value || 'English';
  const notesVal = document.getElementById('patientNotes')?.value.trim() || '';

  const setEl = (id, val) => {
    const el = document.getElementById(id);
    if (el) el.textContent = val;
  };
  setEl('revMode', modeText);
  setEl('revDateSlot', dateVal ? (slotVal ? `${dateVal} • ${slotVal}` : `${dateVal} • Select a slot`) : 'Select date & slot');
  const demoParts = [];
  if (ageVal) demoParts.push(`${ageVal} yrs`);
  if (sexVal) demoParts.push(sexVal);
  const demoStr = demoParts.length ? ` (${demoParts.join(', ')})` : '';
  setEl('revPatient', nameVal ? `${nameVal}${demoStr}${phoneVal ? ' • ' + phoneVal : ''} • ${langVal}` : 'Enter patient name, age, sex & phone');
  setEl('revReason', notesVal.length >= 10 ? (notesVal.length > 70 ? notesVal.slice(0, 67) + '...' : notesVal) : (notesVal ? `${notesVal} (${notesVal.length}/10 chars min)` : 'Pending brief reason'));
  setEl('revFee', `₹${fee}`);

  const s1 = !!mode;
  const s2 = !!(dateVal && slotVal);
  const s3 = !!(
    nameVal.length >= 2 &&
    /^\d+$/.test(ageVal) && Number(ageVal) >= 0 && Number(ageVal) <= 120 &&
    sexVal &&
    phoneVal.replace(/\D/g, '').length >= 10 &&
    addressVal.length >= 10
  );
  const s4 = notesVal.length >= 10;
  const completedCount = [s1, s2, s3, s4].filter(Boolean).length;
  const bar = document.getElementById('bookingProgressFill');
  if (bar) {
    const pct = Math.max(16, Math.round(((completedCount + (s4 ? 1 : 0)) / 6) * 100));
    bar.style.width = `${pct}%`;
  }
  const pills = [
    { id: 'stepPill1', done: s1 },
    { id: 'stepPill2', done: s2 },
    { id: 'stepPill3', done: s3 },
    { id: 'stepPill4', done: s4 },
    { id: 'stepPill5', done: s1 && s2 && s3 && s4 },
    { id: 'stepPill6', done: false }
  ];
  pills.forEach(p => {
    const el = document.getElementById(p.id);
    if (!el) return;
    const wasDone = el.classList.contains('is-step-done');
    el.classList.toggle('is-step-done', p.done);
    if (!wasDone && p.done) {
      el.classList.remove('just-completed');
      void el.offsetWidth;
      el.classList.add('just-completed');
    }
  });
}

function initStickyHeaderDepth() {
  if (window._stickyHeaderDepthBound) return;
  window._stickyHeaderDepthBound = true;
  const update = () => {
    const header = document.querySelector('header.glass-nav');
    if (header) header.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  window.addEventListener('scroll', update, { passive: true });
  update();
}

function initStatCountUps() {
  const els = Array.from(document.querySelectorAll('[data-count-up]'));
  if (!els.length) return;
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced) return;

  const guDigits = ['૦', '૧', '૨', '૩', '૪', '૫', '૬', '૭', '૮', '૯'];
  const toLocalizedDigit = (n, hasGujarati) => hasGujarati
    ? String(n).replace(/\d/g, d => guDigits[Number(d)])
    : String(n);

  const animateEl = (el) => {
    if (el.dataset.counted === 'true') return;
    el.dataset.counted = 'true';
    const rawText = (el.textContent || '').trim();
    const targetVal = parseInt(el.getAttribute('data-count-up') || '0', 10);
    if (!targetVal || isNaN(targetVal)) return;
    const hasGujarati = /[\u0AE6-\u0AEF]/.test(rawText);
    const suffixMatch = rawText.replace(/^[\d\u0AE6-\u0AEF]+/, '');
    const duration = 850;
    const start = performance.now();

    const step = (now) => {
      const progress = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - progress, 3);
      const current = Math.round(eased * targetVal);
      el.textContent = toLocalizedDigit(current, hasGujarati) + (suffixMatch || '+ Yrs');
      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        el.textContent = toLocalizedDigit(targetVal, hasGujarati) + (suffixMatch || '+ Yrs');
      }
    };
    requestAnimationFrame(step);
  };

  if (typeof IntersectionObserver === 'undefined') {
    els.forEach(animateEl);
    return;
  }
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateEl(entry.target);
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.25 });
  els.forEach(el => obs.observe(el));
}

function initModalEscapeClose() {
  if (window._modalEscapeBound) return;
  window._modalEscapeBound = true;
  const modalIds = [
    'patientFeedbackModal',
    'bookingSuccessModal',
    'myBookingsModal',
    'doctorStoryModal',
    'certificatePreviewModal',
    'medicalDisclaimerModal',
    'privacyPolicyModal'
  ];
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    for (let i = modalIds.length - 1; i >= 0; i--) {
      const m = document.getElementById(modalIds[i]);
      if (m && !m.classList.contains('hidden')) {
        m.classList.add('hidden');
        break;
      }
    }
  });
}

function initScrollReveals() {
  const targets = Array.from(document.querySelectorAll('[data-reveal]'));
  if (!targets.length) return;
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced || typeof IntersectionObserver === 'undefined') {
    targets.forEach(el => el.classList.add('is-visible'));
    return;
  }
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        obs.unobserve(entry.target);
      }
    });
  }, { threshold: 0.01, rootMargin: '0px 0px -20px 0px' });

  const revealAboveOrInView = () => {
    targets.forEach(el => {
      if (el.classList.contains('is-visible')) return;
      const rect = el.getBoundingClientRect();
      if (rect.top <= window.innerHeight + 24) {
        el.classList.add('is-visible');
        obs.unobserve(el);
      }
    });
  };

  targets.forEach(el => {
    el.classList.add('reveal-block');
    if (window.location.hash && `#${el.id}` === window.location.hash) {
      el.classList.add('is-visible');
    } else {
      obs.observe(el);
    }
  });
  revealAboveOrInView();
  requestAnimationFrame(revealAboveOrInView);
  window.addEventListener('load', revealAboveOrInView, { once: true });
  window.addEventListener('hashchange', revealAboveOrInView);
  window.addEventListener('resize', revealAboveOrInView, { passive: true });
}

function initBackToTopButton() {
  let btn = document.getElementById('backToTopBtn');
  if (!btn) {
    btn = document.createElement('button');
    btn.id = 'backToTopBtn';
    btn.type = 'button';
    btn.className = 'back-to-top-btn';
    btn.setAttribute('aria-label', 'Back to top');
    btn.setAttribute('title', 'Back to top');
    btn.innerHTML = '<i data-lucide="arrow-up" class="w-5 h-5"></i>';
    btn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
    document.body.appendChild(btn);
    initLucideIcons();
  }
  let rafPending = false;
  const update = () => {
    rafPending = false;
    btn.classList.toggle('is-visible', window.scrollY > 360);
  };
  const onScroll = () => {
    if (rafPending) return;
    rafPending = true;
    requestAnimationFrame(update);
  };
  if (!window._backToTopBound) {
    window._backToTopBound = true;
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
  }
  update();
}

function initStickyMobileCta() {
  const bar = document.getElementById('mobileStickyBookBar');
  if (!bar) return;
  let rafPending = false;
  const update = () => {
    rafPending = false;
    if (window.innerWidth >= 768) return;
    const bookForm = document.getElementById('book-appointment') || document.getElementById('appointmentForm');
    let nearForm = false;
    if (bookForm) {
      const r = bookForm.getBoundingClientRect();
      nearForm = r.top < window.innerHeight * 0.75 && r.bottom > 120;
    }
    const show = window.scrollY > 420 && !nearForm;
    bar.classList.toggle('translate-y-full', !show);
    bar.classList.toggle('pointer-events-none', !show);
    bar.classList.toggle('opacity-0', !show);
  };
  const onScroll = () => {
    if (rafPending || window.innerWidth >= 768) return;
    rafPending = true;
    requestAnimationFrame(update);
  };
  if (!window._stickyCtaBound) {
    window._stickyCtaBound = true;
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
  }
  update();
}

// ============================================================
// INTERACTIVE "WHY CHOOSE US" CLINICAL PILLAR EXPLORER
// ============================================================
const WHY_PILLARS_DATA = [
  {
    keyTitle: 'why5Title',
    keyDesc: 'why5Desc',
    icon: 'heart-handshake',
    tag: { en: 'Patient Experience', gu: 'દર્દી-કેન્દ્રિત અનુભવ', hi: 'रोगी-केंद्रित देखभाल' },
    benefit: {
      en: 'Dedicated one-on-one time to trace root lifestyle, digestion, and stress patterns rather than a rushed 5-minute prescription.',
      gu: 'ઉતાવળ વગર શાંતિથી તમારા મૂળ લક્ષણો, પાચન અને જીવનશૈલીની પૂરી સમજ સાથે વ્યક્તિગત માર્ગદર્શન.',
      hi: 'जल्दबाजी के बिना शांति से आपकी पाचन स्थिति, जीवनशैली और मूल कारणों की गहन जाँच।'
    },
    ctaText: { en: 'Schedule Your Consultation', gu: 'એપોઇન્ટમેન્ટ બુક કરો', hi: 'परामर्श बुक करें' },
    ctaHref: '/book-appointment'
  },
  {
    keyTitle: 'why4Title',
    keyDesc: 'why4Desc',
    icon: 'sparkles',
    tag: { en: 'Tailored Protocol', gu: 'વ્યક્તિગત ઉપચાર', hi: 'व्यक्तिगत उपचार' },
    benefit: {
      en: 'Your guidance adapts to your Prakriti, home kitchen staples, climate, and daily schedule — never cookie-cutter kits.',
      gu: 'તમારી પ્રકૃતિ, ઘરની રસોઈ અને દિનચર્યાને અનુરૂપ વ્યવહારુ આહાર અને ઔષધીય યોજના.',
      hi: 'आपकी प्रकृति, घर के भोजन और दिनचर्या के अनुकूल व्यावहारिक आहार व आयुर्वेदिक मार्गदर्शन।'
    },
    ctaText: { en: 'Explore Treatment Services', gu: 'સેવાઓ જુઓ', hi: 'उपचार सेवाएँ देखें' },
    ctaHref: '#services'
  },
  {
    keyTitle: 'why3Title',
    keyDesc: 'why3Desc',
    icon: 'graduation-cap',
    tag: { en: 'Academic Rigour', gu: 'BAMS યોગ્યતા', hi: 'BAMS योग्यता' },
    benefit: {
      en: 'Full 5.5-year university-level BAMS medical training covering classical Charaka, Sushruta, Ashtanga Hridaya & Nadi Pariksha.',
      gu: 'શાસ્ત્રીય ચરક સંહિતા, દ્રવ્યગુણ અને નાડી પરીક્ષા આધારિત માન્ય BAMS તબીબી શિક્ષણ.',
      hi: 'शास्त्रीय चरक संहिता, द्रव्यगुण और नाड़ी परीक्षा आधारित मान्यता प्राप्त BAMS चिकित्सा शिक्षा।'
    },
    ctaText: { en: 'Meet Dr. Apkesha Patel', gu: 'ડૉ. અપેક્ષા પટેલ વિશે', hi: 'डॉ. अपेक्षा पटेल के बारे में' },
    ctaHref: '/about'
  },
  {
    keyTitle: 'why2Title',
    keyDesc: 'why2Desc',
    icon: 'building-2',
    tag: { en: 'Public Health Service', gu: 'સરકારી PHC અનુભવ', hi: 'सरकारी PHC अनुभव' },
    benefit: {
      en: 'Frontline diagnostic discernment built by serving thousands of community families as an AYUSH Medical Officer in Gujarat.',
      gu: 'ગુજરાતના સરકારી પ્રાથમિક આરોગ્ય કેન્દ્ર (PHC) માં આયુષ મેડિકલ ઓફિસર તરીકેની સીધી ક્લિનિકલ સેવા.',
      hi: 'गुजरात के सरकारी प्राथमिक स्वास्थ्य केंद्र (PHC) में आयुष मेडिकल ऑफिसर के रूप में जमीनी चिकित्सकीय अनुभव।'
    },
    ctaText: { en: 'View Full Credentials', gu: 'લાયકાત વિગતો જુઓ', hi: 'योग्यता विवरण देखें' },
    ctaHref: '#education'
  },
  {
    keyTitle: 'why1Title',
    keyDesc: 'why1Desc',
    icon: 'award',
    tag: { en: 'Clinical Depth', gu: '૪+ વર્ષનો અનુભવ', hi: '4+ वर्षों का अनुभव' },
    benefit: {
      en: 'Real-world clinical experience guiding chronic digestive, joint, skin, women’s health, and stress-sleep recovery plans.',
      gu: 'પાચન, સાંધાના દુખાવા, ત્વચા, સ્ત્રી આરોગ્ય અને ઊંઘની સમસ્યાઓમાં અનુભવી માર્ગદર્શન.',
      hi: 'पाचन, जोड़ों के दर्द, त्वचा, महिला स्वास्थ्य और तनाव-नींद की समस्याओं में अनुभवी देखभाल।'
    },
    ctaText: { en: 'Book Clinic or Video OPD', gu: 'ક્લિનિક અથવા વિડિઓ બુક કરો', hi: 'क्लिनिक या वीडियो बुक करें' },
    ctaHref: '/book-appointment'
  },
  {
    keyTitle: 'why6Title',
    keyDesc: 'why6Desc',
    icon: 'languages',
    tag: { en: 'Trilingual Comfort', gu: 'ગુજરાતી · हिन्दी · EN', hi: 'गुजराती · हिन्दी · EN' },
    benefit: {
      en: 'Speak freely with your doctor in Gujarati, Hindi, or English — making elder and family consultations effortless.',
      gu: 'પરિવારના વડીલો સહિત સૌ માટે ગુજરાતી, હિન્દી અથવા અંગ્રેજીમાં સરળ અને સ્પષ્ટ સંવાદ.',
      hi: 'परिवार के बुजुर्गों सहित सभी के लिए गुजराती, हिंदी या अंग्रेजी में सहज संवाद।'
    },
    ctaText: { en: 'Online Video Consultation', gu: 'ઓનલાઈન પરામર્શ', hi: 'ऑनलाइन परामर्श' },
    ctaHref: '/online-consultation'
  },
  {
    keyTitle: 'why7Title',
    keyDesc: 'why7Desc',
    icon: 'indian-rupee',
    tag: { en: 'Zero Hidden Fees', gu: 'પારદર્શક ફી', hi: 'पारदर्शी शुल्क' },
    benefit: {
      en: 'Clear fixed fee (₹600 Online Video • ₹500 Lunawada Clinic) covering full consultation, prescription PDF & diet guidance.',
      gu: 'નિયત અને પારદર્શક ફી (₹600 ઓનલાઈન • ₹500 ક્લિનિક) — કોઈ છુપા ચાર્જ કે ફરજિયાત કિટ નહીં.',
      hi: 'स्पष्ट शुल्क (₹600 ऑनलाइन • ₹500 क्लिनिक) — बिना किसी छिपे चार्ज या अनिवार्य किट के।'
    },
    ctaText: { en: 'Compare Consultation Modes', gu: 'પરામર્શ વિકલ્પો જુઓ', hi: 'परामर्श विकल्प देखें' },
    ctaHref: '#consultation-modes'
  },
  {
    keyTitle: 'why8Title',
    keyDesc: 'why8Desc',
    icon: 'shield-check',
    tag: { en: 'Verified & Private', gu: 'સુરક્ષિત અને ગોપનીય', hi: 'सुरक्षित व गोपनीय' },
    benefit: {
      en: 'Protected Razorpay payment confirmation, downloadable clinic receipts, and strictly private patient consultation records.',
      gu: 'સુરક્ષિત પેમેન્ટ, અધિકૃત PDF રસીદ અને સંપૂર્ણપણે ખાનગી દર્દી આરોગ્ય નોંધ.',
      hi: 'सुरक्षित भुगतान, आधिकारिक PDF रसीद और पूर्णतः गोपनीय रोगी स्वास्थ्य रिकॉर्ड।'
    },
    ctaText: { en: 'Book Secure Slot Now', gu: 'સુરક્ષિત સ્લોટ બુક કરો', hi: 'सुरक्षित स्लॉट बुक करें' },
    ctaHref: '/book-appointment'
  }
];

function renderWhySpotlight(index, animateSwap = true) {
  const safeIndex = ((index % WHY_PILLARS_DATA.length) + WHY_PILLARS_DATA.length) % WHY_PILLARS_DATA.length;
  window._activeWhyIndex = safeIndex;
  const item = WHY_PILLARS_DATA[safeIndex];
  const lang = currentLang || 'en';

  const tabs = document.querySelectorAll('#whyConsultTabs .why-pillar-tab');
  tabs.forEach((btn, idx) => {
    const active = idx === safeIndex;
    btn.classList.toggle('is-active-pillar', active);
    btn.setAttribute('aria-selected', active ? 'true' : 'false');
  });

  const counterEl = document.getElementById('whySpotlightCounter');
  const tagEl = document.getElementById('whySpotlightTag');
  const titleEl = document.getElementById('whySpotlightTitle');
  const descEl = document.getElementById('whySpotlightDesc');
  const benefitEl = document.getElementById('whySpotlightBenefit');
  const iconWrap = document.getElementById('whySpotlightIconWrap');
  const ctaEl = document.getElementById('whySpotlightCta');
  const ctaTextEl = document.getElementById('whySpotlightCtaText');
  const bodyEl = document.getElementById('whySpotlightBody');
  const dotsWrap = document.getElementById('whyProgressDots');

  if (counterEl) counterEl.textContent = `${String(safeIndex + 1).padStart(2, '0')} / 08`;
  if (tagEl) tagEl.textContent = item.tag[lang] || item.tag.en;
  if (titleEl) titleEl.textContent = t(item.keyTitle);
  if (descEl) descEl.textContent = t(item.keyDesc);
  if (benefitEl) benefitEl.textContent = item.benefit[lang] || item.benefit.en;
  if (ctaEl) ctaEl.setAttribute('href', item.ctaHref);
  if (ctaTextEl) ctaTextEl.textContent = item.ctaText[lang] || item.ctaText.en;

  if (iconWrap) {
    iconWrap.innerHTML = `<i data-lucide="${item.icon}" class="w-6 h-6 text-white"></i>`;
    initLucideIcons();
  }

  if (dotsWrap) {
    dotsWrap.innerHTML = WHY_PILLARS_DATA.map((_, idx) =>
      `<button type="button" data-why-dot="${idx}" aria-label="Show pillar ${idx + 1}" class="h-1.5 rounded-full transition-all ${idx === safeIndex ? 'bg-forest' : 'bg-sage hover:bg-forest/50'}"></button>`
    ).join('');
  }

  if (animateSwap && bodyEl) {
    bodyEl.classList.remove('why-spotlight-swap');
    void bodyEl.offsetWidth;
    bodyEl.classList.add('why-spotlight-swap');
  }
}

function initWhyConsultInteractive() {
  const tabsWrap = document.getElementById('whyConsultTabs');
  const spotlightCard = document.getElementById('whySpotlightCard');
  if (!tabsWrap || !spotlightCard) return;

  renderWhySpotlight(window._activeWhyIndex || 0, false);

  if (tabsWrap.dataset.bound === 'true') return;
  tabsWrap.dataset.bound = 'true';

  tabsWrap.addEventListener('click', (e) => {
    const btn = e.target.closest('.why-pillar-tab');
    if (!btn) return;
    const idx = parseInt(btn.getAttribute('data-why-index') || '0', 10);
    renderWhySpotlight(idx, true);
  });

  const prevBtn = document.getElementById('whyPrevBtn');
  const nextBtn = document.getElementById('whyNextBtn');
  const dotsWrap = document.getElementById('whyProgressDots');

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      renderWhySpotlight((window._activeWhyIndex || 0) - 1, true);
    });
  }
  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      renderWhySpotlight((window._activeWhyIndex || 0) + 1, true);
    });
  }
  if (dotsWrap) {
    dotsWrap.addEventListener('click', (e) => {
      const dot = e.target.closest('[data-why-dot]');
      if (!dot) return;
      renderWhySpotlight(parseInt(dot.getAttribute('data-why-dot') || '0', 10), true);
    });
  }
}
