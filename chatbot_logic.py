import re

# ══════════════════════════════════════════════════════════════════════════════
#  ALL MEWAR UNIVERSITY DATA — HARDCODED (no external API)
# ══════════════════════════════════════════════════════════════════════════════

UNI = {
    "name":        "Mewar University",
    "type":        "State Private Autonomous University",
    "established": 2009,
    "location":    "NH-48, Gangarar, Chittorgarh, Rajasthan 312901",
    "phone":       "1800 121 8086",
    "email":       "info@mewaruniversity.org",
    "website":     "https://www.mewaruniversity.org",
    "hours":       "Monday to Saturday, 9:00 AM to 4:00 PM",
    "chairman":    "Dr. Ashok Kumar Gadiya",
    "social": {
        "facebook":  "https://www.facebook.com/mewaruniversity/",
        "instagram": "https://www.instagram.com/universitymewar",
        "twitter":   "https://twitter.com/universitymewar",
        "linkedin":  "https://www.linkedin.com/in/mewaruniversity/",
        "youtube":   "https://youtu.be/jrSSBrfuQTo",
    },
}

HOSTEL = {
    "national_fee":      120000,
    "international_fee": 3000,
    "mess_veg":          125000,
    "mess_nonveg":       170000,
    "mess_timings":      "Breakfast: 7:30 AM – 9:00 AM  |  Lunch: 12:30 PM – 2:00 PM  |  Dinner: 7:30 PM – 9:00 PM",
    "amenities": [
        "Furnished rooms", "Wi-Fi", "24/7 Security",
        "Continuous water supply", "Separate Boys & Girls Hostels",
    ],
}

# Each course: name, duration, national_fee (INR/yr), international_fee (USD/yr)
COURSES = {
    "Faculty of Engineering & Technology": [
        {"name": "B.Tech.",               "duration": "4 years", "national_fee": 170000, "international_fee": 3000},
        {"name": "M.Tech.",               "duration": "2 years", "national_fee": 110000, "international_fee": 2500},
        {"name": "Diploma (Engineering)", "duration": "3 years", "national_fee":  65000, "international_fee": 1500},
    ],
    "Faculty of Management & Commerce": [
        {"name": "MBA",     "duration": "2 years", "national_fee": 95000, "international_fee": 1800},
        {"name": "BBA",     "duration": "3 years", "national_fee": 75000, "international_fee": 1500},
        {"name": "BBA+MBA", "duration": "5 years", "national_fee": 85000, "international_fee": 1700},
        {"name": "B.Com",   "duration": "3 years", "national_fee": 55000, "international_fee": 1200},
        {"name": "M.Com",   "duration": "2 years", "national_fee": 60000, "international_fee": 1300},
    ],
    "Faculty of Science & Technology": [
        {"name": "B.Sc.", "duration": "3 years", "national_fee": 60000, "international_fee": 1200},
        {"name": "M.Sc.", "duration": "2 years", "national_fee": 80000, "international_fee": 1600},
    ],
    "Faculty of Agriculture & Veterinary Science": [
        {"name": "B.Sc. Agriculture", "duration": "4 years", "national_fee": 95000, "international_fee": 2000},
    ],
    "Faculty of Pharmaceutical Sciences": [
        {"name": "B.Pharma", "duration": "4 years", "national_fee": 100000, "international_fee": 2200},
        {"name": "M.Pharma", "duration": "2 years", "national_fee": 110000, "international_fee": 2400},
        {"name": "D.Pharma", "duration": "2 years", "national_fee":  70000, "international_fee": 1600},
    ],
    "Faculty of Computer Science & System Studies": [
        {"name": "BCA", "duration": "3 years", "national_fee": 65000, "international_fee": 1400},
        {"name": "MCA", "duration": "2 years", "national_fee": 80000, "international_fee": 1700},
    ],
    "Faculty of Humanities, Social Sciences & Fine Arts": [
        {"name": "B.A.",   "duration": "3 years", "national_fee": 45000, "international_fee": 1000},
        {"name": "M.A.",   "duration": "2 years", "national_fee": 50000, "international_fee": 1100},
        {"name": "MSW",    "duration": "2 years", "national_fee": 55000, "international_fee": 1200},
        {"name": "BVA/BPA","duration": "4 years", "national_fee": 50000, "international_fee": 1100},
    ],
    "Faculty of Legal Studies": [
        {"name": "LLB", "duration": "3 years", "national_fee": 75000, "international_fee": 1500},
        {"name": "LLM", "duration": "1 year",  "national_fee": 70000, "international_fee": 1400},
    ],
    "Faculty of Education & Psychology": [
        {"name": "B.Ed.", "duration": "2 years", "national_fee": 65000, "international_fee": 1400},
        {"name": "M.Ed.", "duration": "2 years", "national_fee": 70000, "international_fee": 1500},
    ],
    "Faculty of Allied and Healthcare Sciences": [
        {"name": "B.Sc. Nursing", "duration": "4 years", "national_fee": 110000, "international_fee": 2300},
        {"name": "GNM",           "duration": "3 years", "national_fee":  90000, "international_fee": 1900},
    ],
    "Faculty of Alternative Therapy": [
        {"name": "B.Sc. Yoga & Naturopathy", "duration": "3 years", "national_fee": 55000, "international_fee": 1200},
    ],
    "Hospitality and Tourism Management": [
        {"name": "B.Sc. Hospitality & Tourism", "duration": "3 years", "national_fee": 70000, "international_fee": 1500},
    ],
}

FACILITIES = {
    "sports":  ["Cricket", "Football", "Volleyball", "Badminton", "Basketball", "Gymnasium", "Athletics Track"],
    "campus":  [
        "Central Library", "University Hospital", "Solar Power Plant",
        "Green Landscaping", "Herbal Park", "Rainwater Harvesting",
        "Wi-Fi Campus", "Green House", "Waste Management",
        "Differently-abled Friendly Resources",
    ],
    "library":   (
        "The Mewar Library houses thousands of books, research papers, digital resources, "
        "and e-journals covering every department. It provides a dedicated reading room and "
        "access to the SWAYAM portal for online learning."
    ),
    "hospital":  (
        "Mewar University Hospital is located on campus, providing medical care for "
        "students and staff. Website: https://hospital.mewaruniversity.org/"
    ),
    "placement": (
        "The Training & Placement Cell at Mewar University connects students with leading "
        "recruiters from various industries. The cell organises campus drives, skill "
        "development workshops, and internship opportunities."
    ),
}

ADMISSIONS = {
    "process":    "Apply online at https://muenquiry.mewaruniversity.edu.in/ or visit the campus directly.",
    "cuet":       "CUET 2026 admissions are open. Visit https://www.mewaruniversity.org/pages/cuet.aspx",
    "scholarship": (
        "Mewar University Scholarship Scheme is available at https://scholarship.mewaruniversity.org/ "
        "covering merit-based and need-based awards."
    ),
    "documents": [
        "10th Marksheet & Certificate",
        "12th Marksheet & Certificate",
        "Transfer Certificate (TC)",
        "Migration Certificate",
        "Passport-size photographs (4–6)",
        "Government-issued ID Proof (Aadhar / Passport)",
        "Category certificate if applicable (SC/ST/OBC)",
    ],
}

# ══════════════════════════════════════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════════════════════════════════════

def inr(n):
    return f"₹{int(n):,}" if n else "N/A"

def usd(n):
    return f"${int(n):,}" if n else "N/A"

def has(text, *words):
    return any(w in text for w in words)

def all_courses_flat():
    out = []
    for faculty, clist in COURSES.items():
        for c in clist:
            out.append((faculty, c))
    return out

def find_course(text):
    """Return (faculty, course_dict) if user text names a specific course."""
    for faculty, c in all_courses_flat():
        name = c["name"].lower().replace(".", "").replace("+", "").strip()
        variants = {name, name.replace(" ", "")}
        for v in list(variants):
            if v and v in text:
                return faculty, c
    return None, None

def course_line(c):
    return (f"**{c['name']}** — {c.get('duration','N/A')} | "
            f"Indian: {inr(c.get('national_fee'))} / yr | "
            f"International: {usd(c.get('international_fee'))} / yr")

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN RESPONSE FUNCTION  (pure rule-based, no external API)
# ══════════════════════════════════════════════════════════════════════════════

def get_response(user_input):
    t = user_input.lower().strip()
    t = re.sub(r"[?!।,।]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()

    # ── Greetings ─────────────────────────────────────────────────────────────
    greet_words = ["hi", "hello", "hey", "namaste", "namaskar", "hii", "helo",
                   "good morning", "good afternoon", "good evening", "sup", "howdy"]
    if any(t == w or (t.startswith(w) and len(t.split()) <= 3) for w in greet_words):
        return ("Hello! 😊 Namaste! I'm **MewarBot**, your official guide to "
                "**Mewar University**, Chittorgarh, Rajasthan.\n\n"
                "I can help you with:\n"
                "• Courses & fee structure\n"
                "• Hostel & mess details\n"
                "• Admissions & scholarships\n"
                "• Campus facilities\n"
                "• Contact & location\n\n"
                "What would you like to know? 🎓")

    # ── Thank you ─────────────────────────────────────────────────────────────
    if has(t, "thank", "thanks", "shukriya", "dhanyawad"):
        return "You're welcome! 😊 Feel free to ask anything else about Mewar University. 🎓"

    # ── Goodbye ───────────────────────────────────────────────────────────────
    if has(t, "bye", "goodbye", "alvida", "see you", "take care"):
        return "Goodbye! 👋 Best of luck. Visit us at NH-48, Gangarar, Chittorgarh anytime!"

    # ── Chairman / Management ─────────────────────────────────────────────────
    if has(t, "chairman", "chancellor", "vice chancellor", "management", "founder"):
        return (f"👤 **Chairman:** {UNI['chairman']}\n"
                "University Management: https://www.mewaruniversity.org/pages/UniversityManagement.aspx\n"
                "Chairperson's message: https://www.mewaruniversity.org/pages/From_the_Chairpersons_Desk.aspx")

    # ── About University ──────────────────────────────────────────────────────
    if has(t, "about mewar", "about university", "tell me about", "what is mewar",
              "introduce", "established", "founded", "history", "overview", "5d", "philosophy"):
        return (f"🎓 **Mewar University** is a {UNI['type']} located in Chittorgarh, Rajasthan.\n\n"
                f"- **Established:** {UNI['established']}\n"
                f"- **Location:** {UNI['location']}\n"
                f"- **Chairman:** {UNI['chairman']}\n"
                f"- **Phone:** {UNI['phone']} (Toll Free)\n"
                f"- **Website:** {UNI['website']}\n"
                f"- **Working Hours:** {UNI['hours']}\n\n"
                "Mewar University is known for its **5D Philosophy** and the "
                "**'Reach to Unreached'** initiative — making quality higher education accessible.\n\n"
                "It offers 13+ faculties covering Engineering, Management, Science, Law, "
                "Agriculture, Pharmacy, Nursing, Aeronautics, and more.")

    # ── Contact / Address / Location ──────────────────────────────────────────
    if has(t, "contact", "address", "location", "where is", "how to reach",
              "phone number", "email", "toll free", "helpline", "reach mewar", "find mewar"):
        return (f"📍 **Address:** {UNI['location']}\n"
                f"📞 **Toll Free:** {UNI['phone']}\n"
                f"📧 **Email:** {UNI['email']}\n"
                f"🌐 **Website:** {UNI['website']}\n"
                f"🕘 **Working Hours:** {UNI['hours']}\n\n"
                "Contact page: https://www.mewaruniversity.org/pages/Contact_Details.aspx")

    # ── Working Hours ─────────────────────────────────────────────────────────
    if has(t, "college hour", "working hour", "office hour", "college time",
              "when open", "open time", "close time", "timing of college"):
        return (f"🕘 **College Hours:** {UNI['hours']}\n\n"
                "Note: The campus is closed on Sundays.")

    # ── Social Media ──────────────────────────────────────────────────────────
    if has(t, "social media", "facebook", "instagram", "twitter", "linkedin", "youtube", "follow"):
        s = UNI["social"]
        return (f"📱 **Follow Mewar University:**\n"
                f"- Facebook: {s['facebook']}\n"
                f"- Instagram: {s['instagram']}\n"
                f"- Twitter: {s['twitter']}\n"
                f"- LinkedIn: {s['linkedin']}\n"
                f"- YouTube: {s['youtube']}")

    # ── HOSTEL ────────────────────────────────────────────────────────────────
    if "hostel" in t:
        fee_asked = has(t, "fee", "fees", "cost", "charge", "rate", "price", "how much", "rupee", "pay")
        amn_asked = has(t, "facility", "facilities", "amenity", "amenities", "room",
                        "wifi", "wi-fi", "security", "water", "furnished")

        if fee_asked:
            return (f"🏠 **Hostel Fee Structure:**\n"
                    f"- Indian Students: **{inr(HOSTEL['national_fee'])}** per year\n"
                    f"- International Students: **{usd(HOSTEL['international_fee'])}** per year\n\n"
                    "This covers accommodation only. Mess fee is separate.")

        if amn_asked:
            amn = ", ".join(HOSTEL["amenities"])
            return f"🏠 **Hostel Amenities:** {amn}"

        amn = ", ".join(HOSTEL["amenities"])
        return (f"🏠 **Hostel at Mewar University:**\n"
                f"- Separate hostels for **Boys** and **Girls**\n"
                f"- Amenities: {amn}\n"
                f"- Indian Student Fee: **{inr(HOSTEL['national_fee'])}** / year\n"
                f"- International Student Fee: **{usd(HOSTEL['international_fee'])}** / year\n\n"
                "Ask me about mess timings or food fees too!")

    # ── Mess / Food ───────────────────────────────────────────────────────────
    if has(t, "mess", "food", "canteen", "cafeteria", "meal", "lunch", "dinner",
              "breakfast", "eating", "veg", "nonveg"):
        if has(t, "timing", "time", "schedule", "when", "hours", "open"):
            return f"🍽️ **Mess Timings:**\n{HOSTEL['mess_timings']}"
        if has(t, "fee", "fees", "cost", "charge", "price", "how much"):
            return (f"🍽️ **Mess Fee Structure:**\n"
                    f"- Vegetarian: **{inr(HOSTEL['mess_veg'])}** per year\n"
                    f"- Non-Vegetarian: **{inr(HOSTEL['mess_nonveg'])}** per year")
        return (f"🍽️ **Mess / Food at Mewar University:**\n"
                f"- Veg Fee: **{inr(HOSTEL['mess_veg'])}** / year\n"
                f"- Non-Veg Fee: **{inr(HOSTEL['mess_nonveg'])}** / year\n"
                f"- Timings: {HOSTEL['mess_timings']}\n\n"
                "Both vegetarian and non-vegetarian options are served daily.")

    # ── Specific Course Fee ───────────────────────────────────────────────────
    fac_match, course_match = find_course(t)
    if course_match and has(t, "fee", "fees", "cost", "charge", "price",
                               "how much", "rupee", "inr", "dollar"):
        return (f"💰 **Fee for {course_match['name']}**\n"
                f"Faculty: {fac_match}\n\n"
                f"- Duration: {course_match.get('duration', 'N/A')}\n"
                f"- Indian Students: **{inr(course_match['national_fee'])}** per year\n"
                f"- International Students: **{usd(course_match['international_fee'])}** per year\n\n"
                "Full fee structure: https://www.mewaruniversity.org/pages/Course_Fee_Structure.aspx\n"
                "📞 Queries: **1800 121 8086** (Toll Free)")

    # ── All Fees ──────────────────────────────────────────────────────────────
    if has(t, "all fee", "complete fee", "fee structure", "all course fee",
              "total fee", "fee list", "fee chart"):
        lines = ["💰 **Complete Fee Structure — Mewar University**\n"]
        for faculty, clist in COURSES.items():
            lines.append(f"**{faculty}**")
            for c in clist:
                lines.append(f"  • {course_line(c)}")
            lines.append("")
        lines.append(f"**Hostel:** {inr(HOSTEL['national_fee'])}/yr (Indian) | {usd(HOSTEL['international_fee'])}/yr (International)")
        lines.append(f"**Mess Veg:** {inr(HOSTEL['mess_veg'])}/yr  |  **Non-Veg:** {inr(HOSTEL['mess_nonveg'])}/yr")
        lines.append("\nFull details: https://www.mewaruniversity.org/pages/Course_Fee_Structure.aspx")
        return "\n".join(lines)

    # ── Specific Course Info (no fee keyword) ─────────────────────────────────
    if course_match:
        return (f"🎓 **{course_match['name']}** — {fac_match}\n\n"
                f"- Duration: {course_match.get('duration', 'N/A')}\n"
                f"- Indian Fee: {inr(course_match['national_fee'])} / year\n"
                f"- International Fee: {usd(course_match['international_fee'])} / year\n\n"
                "Ask me about admissions or any other course!")

    # ── List All Courses ──────────────────────────────────────────────────────
    if has(t, "course", "courses", "programme", "programs", "department",
              "what do you offer", "available", "list of", "all course",
              "degree", "stream", "subject", "faculty", "which course"):
        lines = ["🎓 **Courses offered at Mewar University:**\n"]
        for faculty, clist in COURSES.items():
            names = " | ".join(c["name"] for c in clist)
            lines.append(f"**{faculty}**\n  {names}\n")
        lines.append("Ask about any specific course for fee & duration details!")
        return "\n".join(lines)

    # ── Fee (generic, no course match) ────────────────────────────────────────
    if has(t, "fee", "fees", "cost", "price", "how much", "rupee"):
        return ("💰 Please specify the course you're asking about for exact fees.\n\n"
                "**Example:** 'What is the fee for B.Tech?' or 'MBA fees?'\n\n"
                "Or say **'fee structure'** to see all course fees at once.\n"
                "Full details: https://www.mewaruniversity.org/pages/Course_Fee_Structure.aspx")

    # ── Admissions ────────────────────────────────────────────────────────────
    if has(t, "admission", "apply", "enrol", "enroll", "register", "join mewar",
              "application", "how to get", "documents required", "document needed"):
        docs = "\n".join(f"  • {d}" for d in ADMISSIONS["documents"])
        return (f"📋 **Admissions at Mewar University:**\n\n"
                f"**How to Apply:**\n  {ADMISSIONS['process']}\n\n"
                f"**CUET 2026:** {ADMISSIONS['cuet']}\n\n"
                f"**Required Documents:**\n{docs}\n\n"
                "📞 Admission helpline: **1800 121 8086** (Toll Free)")

    # ── Scholarship ───────────────────────────────────────────────────────────
    if has(t, "scholarship", "financial aid", "merit", "fee concession",
              "free", "bursary", "award"):
        return (f"🏆 **Scholarships at Mewar University:**\n\n"
                f"{ADMISSIONS['scholarship']}\n\n"
                "- Scholarships & Awards: https://www.mewaruniversity.org/pages/Scholarships_and_Awards.aspx\n"
                "- Apply at: https://scholarship.mewaruniversity.org/\n"
                "📞 Eligibility queries: **1800 121 8086**")

    # ── CUET ──────────────────────────────────────────────────────────────────
    if has(t, "cuet", "entrance exam", "entrance test", "common university entrance"):
        return (f"📝 **CUET 2026:**\n\n"
                f"{ADMISSIONS['cuet']}\n\n"
                "Details: https://www.mewaruniversity.org/pages/cuet.aspx\n"
                "📞 **1800 121 8086**")

    # ── Sports ────────────────────────────────────────────────────────────────
    if has(t, "sport", "gym", "cricket", "football", "volleyball",
              "basketball", "badminton", "athletics", "fitness", "ground", "field"):
        sports = ", ".join(FACILITIES["sports"])
        return (f"⚽ **Sports Facilities at Mewar University:**\n\n"
                f"{sports}\n\n"
                "The campus has dedicated sports grounds and a fully-equipped gymnasium for students.")

    # ── Library ───────────────────────────────────────────────────────────────
    if has(t, "library", "book", "journal", "research paper", "e-library",
              "reading room", "swayam"):
        return (f"📚 **Mewar Library:**\n\n"
                f"{FACILITIES['library']}\n\n"
                "More: http://www.mewaruniversity.org/pages/Mewar_Library.aspx")

    # ── Hospital ──────────────────────────────────────────────────────────────
    if has(t, "hospital", "medical", "health", "doctor", "clinic", "nurse",
              "healthcare", "dispensary"):
        return f"🏥 **Mewar University Hospital:**\n\n{FACILITIES['hospital']}"

    # ── Placement ─────────────────────────────────────────────────────────────
    if has(t, "placement", "job", "career", "recruit", "internship",
              "campus placement", "hiring"):
        return (f"💼 **Training & Placement:**\n\n"
                f"{FACILITIES['placement']}\n\n"
                "Visit: http://www.mewaruniversity.org/pages/Training_and_Placement.aspx")

    # ── Campus / Facilities ───────────────────────────────────────────────────
    if has(t, "campus", "infrastructure", "facility", "facilities", "solar",
              "green campus", "environment", "wifi on campus", "green house", "herbal"):
        camp   = "\n  • ".join(FACILITIES["campus"])
        sports = ", ".join(FACILITIES["sports"])
        return (f"🏛️ **Campus Facilities at Mewar University:**\n\n"
                f"  • {camp}\n\n"
                f"**Sports:** {sports}\n\n"
                "Campus overview: http://www.mewaruniversity.org/pages/Campus.aspx")

    # ── NIRF / Ranking / NAAC ────────────────────────────────────────────────
    if has(t, "nirf", "rank", "ranking", "rating", "accreditation", "naac", "recognition"):
        return ("📊 **NIRF & Accreditation:**\n\n"
                "Mewar University participates in NIRF rankings across multiple categories:\n"
                "- Engineering\n- Agriculture\n- Pharmacy\n- Overall\n\n"
                "NIRF Data: https://www.mewaruniversity.org/pages/NIRF_DATA_2020.aspx\n"
                "NAAC: http://www.mewaruniversity.org/pages/NAAC_PEER_TEAM_VISIT.aspx")

    # ── ERP / Portal ──────────────────────────────────────────────────────────
    if has(t, "erp", "student portal", "online portal", "portal login", "result", "attendance"):
        return ("🖥️ **Student ERP Portal:**\n\n"
                "https://portal.mewaruniversity.edu.in/\n\n"
                "Login with your university credentials to access results, attendance, timetable, and more.")

    # ── DigiLocker / Certificate ──────────────────────────────────────────────
    if has(t, "digilocker", "certificate", "degree certificate",
              "document download", "marksheet download"):
        return ("📄 **Certificates & DigiLocker:**\n\n"
                "- DigiLocker: https://accounts.digilocker.gov.in/signup/smart_v2/379ac6edfdfefc794b200e17ec1dec34--en\n"
                "- Online Certificate Application: https://www.mewaruniversity.org/pages/Online%20Certificate%20Application.aspx\n\n"
                "📞 For certificate queries call: **1800 121 8086**")

    # ── Alumni / Convocation ──────────────────────────────────────────────────
    if has(t, "alumni", "old student", "graduate", "convocation", "alumnus", "alumna"):
        return ("🎓 **Alumni & Convocation:**\n\n"
                "- Alumni Portal: https://alumni.mewaruniversity.org\n"
                "- Convocation 2025: https://www.mewaruniversity.org/pages/Convocation2025.aspx")

    # ── Nepal / International Admissions ─────────────────────────────────────
    if has(t, "nepal", "international student", "foreign student",
              "international admission", "abroad"):
        return ("🌏 **International / Nepal Admissions:**\n\n"
                "Mewar University warmly welcomes international students from around the world.\n\n"
                "- Nepal Admissions: https://nepal.mewaruniversity.org\n"
                "- General Admissions: https://muenquiry.mewaruniversity.edu.in/\n"
                "📞 **1800 121 8086**")

    # ── Pay Online ────────────────────────────────────────────────────────────
    if has(t, "pay online", "payment", "pay fee", "online payment",
              "fee payment", "pay now"):
        return ("💳 **Pay Fees Online:**\n\n"
                "https://www.mewaruniversity.org/pages/Pay_Online.aspx\n\n"
                "📞 Payment queries: **1800 121 8086**")

    # ── IQAC ──────────────────────────────────────────────────────────────────
    if has(t, "iqac", "quality assurance", "internal quality"):
        return ("📋 **IQAC — Internal Quality Assurance Cell:**\n\n"
                "https://www.mewaruniversity.org/pages/INTERNAL_QUALITY_ASSURANCE_CELL.aspx\n\n"
                "Committee members, minutes, and student redressal info available at the link above.")

    # ── MU Act ────────────────────────────────────────────────────────────────
    if has(t, "mu act", "university act", "act mewar", "legislation"):
        return "📜 **MU Act:** https://www.mewaruniversity.org/pages/MU_Act.aspx"

    # ── Examination ───────────────────────────────────────────────────────────
    if has(t, "exam", "examination", "timetable", "time table", "schedule", "test"):
        return ("📝 **Examination:**\n\n"
                "Exam schedule and updates: http://www.mewaruniversity.org/pages/Examination.aspx\n"
                "ERP Portal (results & schedule): https://portal.mewaruniversity.edu.in/\n"
                "📞 **1800 121 8086**")

    # ── Code of Conduct ───────────────────────────────────────────────────────
    if has(t, "code of conduct", "rules", "regulation", "discipline"):
        return ("📜 **Code of Conduct:**\n\n"
                "http://www.mewaruniversity.org/pages/Code_of_Conduct.aspx\n\n"
                "All students are expected to follow the university's code of conduct and rules.")

    # ── Vision / Mission ──────────────────────────────────────────────────────
    if has(t, "vision", "mission", "objective", "goal", "aim"):
        return ("🌟 **Vision, Mission & Objectives:**\n\n"
                "http://www.mewaruniversity.org/pages/Vision_|_Mission_|_Objectives.aspx\n\n"
                "Mewar University is driven by its **5D Philosophy** and the mission of "
                "**'Reach to Unreached'** — bringing quality education to every corner of society.")

    # ── Aeronautical / Flying ─────────────────────────────────────────────────
    if has(t, "aeronautical", "aviation", "flying", "pilot", "aircraft", "bsc aero"):
        return ("✈️ **B.Sc. Aeronautical (Flying Club):**\n\n"
                "Mewar University offers an aeronautical programme through its Flying Club.\n"
                "Website: https://mewarflyingclub.com\n"
                "📞 **1800 121 8086**")

    # ── Fallback ──────────────────────────────────────────────────────────────
    return ("I'm sorry, I didn't quite understand that. 🤔\n\n"
            "You can ask me about:\n"
            "• **Courses & Fees** — B.Tech, MBA, BCA, LLB, Nursing and more\n"
            "• **Hostel & Mess** — fees, facilities, timings\n"
            "• **Admissions** — how to apply, CUET 2026, documents\n"
            "• **Scholarships** — merit & financial aid\n"
            "• **Campus** — library, hospital, sports, placement\n"
            "• **Contact** — address, phone, social media\n\n"
            "📞 Or call us directly: **1800 121 8086** (Toll Free)")
