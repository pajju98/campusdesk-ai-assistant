"""
chatbot.py — Brain of the Student Query Chatbot
=================================================
Upgrades:
  1. Multi-dataset modular loader (data/colleges.json, data/iits.json,
     data/nits.json, data/karnataka_engineering.json).
  2. Full support for ALL 23 IITs, ALL 31 NITs (+ IIEST Shibpur), and
     40+ premier Karnataka Engineering Colleges across 4 distinct regions.
  3. Official KEA / KCET code queries (e.g., 'kcet code for rvce', 'kea code of mite').
  4. JoSAA 50% Home State (HS) vs Other State (OS) Quota policy handlers for NITs.
  5. Regional & City filters: Coastal Karnataka (Mangaluru/Udupi/Dakshina Kannada),
     Bengaluru Region, Mysuru & South, Central & North Karnataka, All IITs, All NITs.
  6. Python standard library difflib (SequenceMatcher, get_close_matches) with
     word-level normalization & spell correction (cutoff=0.72).
  7. Word-order-independent Bag-of-Words / Token-Set matching.
  8. Side-by-side comparison tables with uniform formatting.
"""

import re
import json
import os
import difflib
from difflib import SequenceMatcher, get_close_matches

# ─────────────────────────────────────────────────────────────────────────────
# 1. MODULAR DATA LOADER: Load & Unify All Datasets
# ─────────────────────────────────────────────────────────────────────────────
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_DIR = os.path.join(_BASE_DIR, "data")

def _load_all_colleges():
    """
    Loads colleges from all 4 datasets in order:
      1. colleges.json (base verified list)
      2. iits.json (all 23 IITs)
      3. nits.json (all 31 NITs + IIEST Shibpur)
      4. karnataka_engineering.json (4 regions of Karnataka colleges)
    Merges duplicate entries so enriched fields are retained seamlessly.
    """
    dataset_files = [
        "colleges.json",
        "iits.json",
        "nits.json",
        "karnataka_engineering.json"
    ]

    seen_ids = {}
    seen_alias_map = {}
    unified_list = []

    for fname in dataset_files:
        fpath = os.path.join(_DATA_DIR, fname)
        if not os.path.exists(fpath):
            continue
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                content = json.load(f)
            colls = content.get("colleges", [])
            for c in colls:
                cid = c.get("id")
                short_names = [s.strip().lower() for s in c.get("short_names", [])]

                matched_existing = None
                if cid and cid in seen_ids:
                    matched_existing = seen_ids[cid]
                else:
                    for s in short_names:
                        if s in seen_alias_map:
                            matched_existing = seen_alias_map[s]
                            break

                if matched_existing:
                    # Merge and enrich existing record
                    for k, v in c.items():
                        if k not in matched_existing or not matched_existing[k]:
                            matched_existing[k] = v
                        elif k == "name" and len(v) > len(matched_existing.get("name", "")):
                            matched_existing[k] = v
                        elif isinstance(v, dict) and isinstance(matched_existing[k], dict):
                            matched_existing[k].update(v)
                        elif isinstance(v, list) and isinstance(matched_existing[k], list):
                            for item in v:
                                if item not in matched_existing[k]:
                                    matched_existing[k].append(item)
                    # Merge aliases
                    for s in short_names:
                        if s not in matched_existing.get("short_names", []):
                            matched_existing.setdefault("short_names", []).append(s)
                        seen_alias_map[s] = matched_existing
                else:
                    if cid:
                        seen_ids[cid] = c
                    for s in short_names:
                        seen_alias_map[s] = c
                    unified_list.append(c)
        except Exception as e:
            print(f"[WARNING] Error reading dataset {fname}: {e}")

    return unified_list

COLLEGES = _load_all_colleges()

# ─────────────────────────────────────────────────────────────────────────────
# 2. ADMISSION & COLLEGE DOMAIN VOCABULARY
# ─────────────────────────────────────────────────────────────────────────────
VOCABULARY = [
    # Admission & enrollment terms
    "admission", "admissions", "procedure", "process", "apply", "application",
    "enroll", "enrolment", "registration", "counselling", "allotment", "verification",
    "cutoff", "cutoffs", "ranking", "merit", "code", "kea", "kcet", "quota",
    "home", "state", "other",

    # Fees & finances
    "fees", "fee", "cost", "tuition", "charges", "payment", "expenses", "structure",

    # Courses & academics
    "course", "courses", "branch", "branches", "program", "programs", "btech",
    "undergraduate", "postgraduate", "engineering", "department", "departments",
    "duration", "timings", "timing", "schedule", "hours",

    # Eligibility & exams
    "eligibility", "eligible", "criteria", "qualification", "qualify", "marks",
    "percentage", "score", "scores", "rank", "ranks", "entrance", "exam", "exams",

    # Facilities & outcomes
    "hostel", "accommodation", "residence", "dorm", "housing", "stay",
    "placement", "placements", "package", "salary", "jobs", "recruiters",
    "scholarship", "scholarships", "fellowship", "stipend",

    # Contact & documents
    "contact", "phone", "email", "address", "location", "helpline", "website",
    "documents", "document", "certificates", "certificate", "marksheet", "proof",

    # Institutions & comparisons
    "college", "colleges", "university", "institute", "institutes", "compare",
    "comparison", "difference", "versus", "top", "list", "all", "which",

    # Entrance exams & agencies
    "kcet", "comedk", "jee", "josaa", "csab", "viteee", "met", "wbjee",
    "eamcet", "aeee", "tnea", "mht", "cet", "pessat", "nucat", "dasa",

    # States
    "karnataka", "maharashtra", "delhi", "tamil", "nadu", "telangana", "kerala",
    "bengal", "gujarat", "rajasthan", "punjab", "haryana", "bihar", "odisha",
    "assam", "goa", "uttarakhand", "jharkhand", "chhattisgarh",

    # Cities & Regions in Karnataka
    "bangalore", "bengaluru", "mangaluru", "mangalore", "udupi", "moodabidri",
    "moodbidri", "surathkal", "mysuru", "mysore", "mandya", "hassan",
    "hubli", "hubballi", "dharwad", "belgaum", "belagavi", "bagalkot",
    "tumkur", "tumakuru", "kalaburagi", "gulbarga", "davanagere", "davangere",
    "ballari", "bellary", "puttur", "karkala", "dakshina", "kannada", "coastal",

    # Other Major Cities
    "kolkata", "chennai", "mumbai", "pune", "hyderabad", "calicut", "kozhikode",
    "kanpur", "coimbatore", "vellore", "madras", "bombay", "tiruchirappalli",
    "trichy", "warangal", "rourkela", "nagpur", "jaipur", "prayagraj", "allahabad",
    "silchar", "durgapur", "kurukshetra", "surat", "bhopal", "jalandhar",
    "jamshedpur", "patna", "raipur", "hamirpur",

    # College Acronyms & Short Names
    "rvce", "bmsce", "msrit", "uvce", "pesu", "pesit", "pes", "dsce", "bit",
    "smvit", "bmsit", "rnsit", "cmrit", "nhce", "mvj", "mvjce", "nmit", "bnmit",
    "mite", "nmamit", "nitte", "sahyadri", "sjec", "canara", "aiet", "alvas",
    "yenepoya", "yit", "bearys", "vcet", "smvitm", "sjce", "nie", "vvce",
    "pesce", "mce", "bgsit", "kletech", "bvbcet", "sdmcet", "git", "bec", "sit",
    "pda", "ubdt", "biet", "bldea", "rymec", "nitk", "iisc", "iitm", "iitb",
    "iitd", "iitk", "iith", "iit", "iits", "nit", "nits", "nitt", "nitw",
    "nitr", "vnit", "mnit", "mnnit", "nitc", "iiest", "vit", "coep", "dtu",
    "manipal", "vtu",

    # Common Query Words, Prepositions & Common English terms
    "what", "who", "how", "tell", "show", "about", "offered", "available",
    "require", "required", "hello", "hi", "hey", "greetings", "goodbye", "bye",
    "thanks", "thank", "help", "anna", "au", "the", "best", "food", "india",
    "weather", "is", "in", "for", "and", "of", "to", "with", "between",
    # Additional common words to prevent false spell-corrections to college acronyms
    "submit", "nice", "day", "papers", "paper", "bring", "carry", "mandatory",
    "needed", "specializations", "specialization", "streams", "stream", "timetable",
    "working", "hours", "qualifications", "qualification", "passing", "criteria",
    "minimum", "charges", "tuition", "allotment", "counselling", "counseling",
    "seats", "seat", "steps", "exit", "answers", "question", "located", "affiliated",
    "famous", "recommend", "suggest", "good", "study", "where", "start",
    "end", "daily", "lecture", "offer", "choose", "across", "rated",
    "autonomous", "marksheet", "certificates", "certificate", "fee", "fees"
]

VOCABULARY_SET = set(VOCABULARY)

# ─────────────────────────────────────────────────────────────────────────────
# 3. SYNONYM MAPPING & SPELL CORRECTION (difflib)
# ─────────────────────────────────────────────────────────────────────────────
SYNONYM_MAP = {
    "charges": "fees",
    "charge": "fees",
    "tuition": "fees",
    "expenses": "fees",
    "cost": "fees",
    "costs": "fees",
    "papers": "documents",
    "paper": "documents",
    "certificates": "documents",
    "certificate": "documents",
    "needed": "required",
    "mandatory": "required",
    "bring": "required",
    "carry": "required",
    "submit": "required",
    "streams": "branches",
    "stream": "branches",
    "specializations": "branches",
    "specialization": "branches",
    "programs": "courses",
    "program": "courses",
    "timetable": "timings",
    "counselling": "admission",
    "counseling": "admission",
    "allotment": "admission",
    "qualifications": "eligibility",
    "qualification": "eligibility",
    "passing": "eligibility",
    "exit": "bye",
    "quit": "bye"
}

def normalize_text(text):
    """Lowercases, removes punctuation, and collapses whitespace."""
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def correct_spelling(token):
    """
    Checks if token is close to any word in VOCABULARY using cutoff=0.72.
    Corrects misspellings (e.g. 'admisson' -> 'admission', 'feez' -> 'fees').
    """
    token_lower = token.lower()
    if len(token_lower) <= 2 or token_lower in VOCABULARY_SET or token_lower.isdigit():
        return token_lower
    matches = get_close_matches(token_lower, VOCABULARY, n=1, cutoff=0.72)
    return matches[0] if matches else token_lower

def preprocess_query(user_message):
    """
    Cleans text, applies spelling correction to tokens, expands synonyms,
    and returns: (corrected_sentence, corrected_tokens, expanded_token_set).
    """
    clean = normalize_text(user_message)
    raw_tokens = clean.split()
    corrected_tokens = [correct_spelling(t) for t in raw_tokens]

    # Build token set including both original and canonical synonym root tokens
    expanded_token_set = set(corrected_tokens)
    for t in corrected_tokens:
        if t in SYNONYM_MAP:
            expanded_token_set.add(SYNONYM_MAP[t])

    # Normalize phrase-level synonyms into token set
    if any(p in clean for p in ["working hours", "start and end", "lecture schedule", "daily schedule", "lecture timings"]):
        expanded_token_set.add("timings")
        expanded_token_set.add("schedule")
    if any(p in clean for p in ["seat allotment", "kea counselling", "kcet counselling", "cet admissions", "cet admission"]):
        expanded_token_set.add("admission")
        expanded_token_set.add("kcet")
    if any(p in clean for p in ["passing criteria", "eligibility criteria", "minimum marks", "passing marks"]):
        expanded_token_set.add("eligibility")
        expanded_token_set.add("criteria")
    if any(p in clean for p in ["document verification", "documents required", "verification documents"]):
        expanded_token_set.add("documents")
        expanded_token_set.add("verification")
    if any(p in clean for p in ["have a nice day", "that is all", "answers my question"]):
        expanded_token_set.add("bye")
        expanded_token_set.add("thanks")

    corrected_sentence = " ".join(corrected_tokens)
    return corrected_sentence, corrected_tokens, expanded_token_set

def normalize(text):
    return normalize_text(text)

# ─────────────────────────────────────────────────────────────────────────────
# 4. GENERAL KNOWLEDGE BASE with Token Sets & Patterns
# ─────────────────────────────────────────────────────────────────────────────
KNOWLEDGE_BASE = [
    {
        "intent": "exit_and_gratitude",
        "token_sets": [
            {"bye"}, {"goodbye"}, {"exit"}, {"quit"}, {"see", "you"},
            {"thanks", "bye"}, {"thank", "bye"}, {"thanks"}, {"thank", "you"},
            {"thx"}, {"appreciate"}, {"that", "all"}, {"answers", "question"}
        ],
        "patterns": [
            "thanks for the help bye", "thank you that answers my question",
            "exit chat", "goodbye have a nice day", "that is all for now thank you",
            "thanks", "thank you", "bye", "goodbye", "exit", "quit", "see you",
            "thank you so much", "thanks a lot", "have a nice day", "that is all",
            "take care", "bye bye", "appreciate it", "great help"
        ],
        "response": (
            "👋 <b>You're very welcome! Goodbye and best of luck!</b> Thank you for using the Student Query Chatbot! "
            "Best of luck with your college search and entrance exams. Come back whenever you have more questions. 🎓"
        )
    },
    {
        "intent": "class_timings",
        "token_sets": [
            {"timings"}, {"timing"}, {"schedule"}, {"timetable"},
            {"working", "hours"}, {"start", "end"}, {"lecture", "schedule"},
            {"class", "timings"}, {"college", "timings"}, {"daily", "schedule"},
            {"lecture", "timings"}
        ],
        "patterns": [
            "what are the class timings", "what time does college start and end",
            "tell me the daily lecture schedule", "what are the working hours of the college",
            "college timetable and lecture timings", "class timings", "working hours",
            "daily lecture schedule", "college timetable", "lecture timings",
            "working hours of the college", "daily schedule", "lecture schedule"
        ],
        "response": (
            "⏰ <b>College & Class Timings:</b><br><br>"
            "• <b>Academic Working Days:</b> Monday to Friday (some institutions have alternate working Saturdays).<br>"
            "• <b>Class Hours:</b> Typically <b>9:00 AM to 5:00 PM</b> (or 8:30 AM to 4:30 PM depending on the institution).<br>"
            "• <b>Lecture Duration:</b> 50–60 minutes per lecture period.<br>"
            "• <b>Lunch Break:</b> 12:45 PM to 1:45 PM / 1:00 PM to 2:00 PM.<br>"
            "• <b>Lab & Practical Sessions:</b> Scheduled in afternoon blocks (2:00 PM – 5:00 PM).<br>"
            "• <b>Library Hours:</b> 8:00 AM to 8:00 PM (extended till 10:00 PM during semester examinations).<br><br>"
            "📌 <i>Exact daily timetables are distributed by respective department heads at the start of each academic semester.</i>"
        )
    },
    {
        "intent": "documents_required",
        "token_sets": [
            {"documents", "required"}, {"required", "documents"}, {"documents", "needed"},
            {"documents", "verification"}, {"verification", "documents"}, {"kcet", "documents"},
            {"documents", "kcet"}, {"kcet", "verification"}, {"verification", "kcet"},
            {"documents", "admission"}, {"certificates", "required"}, {"certificates", "needed"},
            {"certificates", "verification"}, {"papers", "verification"}, {"papers", "bring"},
            {"documents", "submit"}, {"mandatory", "certificates"}, {"carry", "verification"},
            {"mandatory", "kcet"}, {"certificates", "kcet"}, {"mandatory", "certificates", "counselling"},
            {"certificates", "counselling"}
        ],
        "patterns": [
            "what documents are required for admission", "list of certificates needed for kea verification",
            "which papers should i bring for document verification", "what documents do i need to submit during college admission",
            "mandatory certificates for kcet counselling", "what all documents must i carry for verification",
            "required documents", "documents needed", "documents required",
            "documents for verification kcet", "kcet verification documents",
            "documents for verification", "verification documents", "documents to submit",
            "kcet documents", "documents for kcet", "what documents are required"
        ],
        "response": (
            "📄 <b>Documents Required for Verification & Admission:</b><br><br>"
            "<b>For KCET / State Document Verification (Originals + 2 Attested Copies):</b><br>"
            "1. Class 10 / SSLC Marks Card / Marksheet (proof of Date of Birth)<br>"
            "2. Class 12 / 2nd PUC Marks Card / Marksheet<br>"
            "3. KCET / Entrance Admit Card and Score Card<br>"
            "4. Study Certificate signed by BEO / DDPU (minimum 7 years of Karnataka study)<br>"
            "5. Rural Study Certificate / Kannada Medium Certificate (if claiming reservation)<br>"
            "6. Caste / Income Certificate (SC/ST/Category-1/2A/2B/3A/3B — Form D/E/F)<br>"
            "7. Aadhar Card and 6–8 passport-size photographs<br><br>"
            "<b>For JoSAA / All-India Admissions:</b><br>"
            "• Class 10 & 12 mark sheets, JEE rank card, JoSAA seat allotment letter, medical certificate, and category certificates.<br><br>"
            "📌 <i>Always check your specific college's admission circular for any additional affidavits.</i>"
        )
    },
    {
        "intent": "general_eligibility",
        "token_sets": [
            {"eligibility"}, {"eligible"}, {"criteria", "engineering"},
            {"minimum", "marks"}, {"qualifications"}, {"qualification"},
            {"passing", "criteria"}, {"eligible", "btech"}, {"eligible", "kcet"},
            {"marks", "required"}, {"passing"}, {"eligible", "kcet", "seats"},
            {"eligible", "engineering"}, {"eligible", "seats"}
        ],
        "patterns": [
            "what is the eligibility criteria for engineering", "who is eligible for btech admission in karnataka",
            "minimum marks required in 12th for be admission", "what qualifications do i need to join engineering",
            "am i eligible for kcet engineering seats with 45 in pcm", "what are the passing criteria to apply for btech",
            "eligibility criteria", "eligibility criteria for engineering", "who is eligible for btech",
            "eligibility for engineering", "passing criteria", "minimum marks required", "qualifications do i need",
            "am i eligible for kcet engineering seats"
        ],
        "response": (
            "✅ <b>Eligibility Criteria for Engineering (B.Tech / B.E.):</b><br><br>"
            "<b>1. Karnataka State Engineering Admissions (KCET / COMEDK):</b><br>"
            "• Passed 2nd PUC / Class 12 / equivalent exam with Physics and Mathematics as compulsory subjects, along with Chemistry / Biotechnology / Biology / Computer Science / Electronics.<br>"
            "• Minimum <b>45% aggregate marks</b> in PCM subjects (<b>40% marks</b> for Karnataka SC, ST, and OBC candidates).<br>"
            "• Must appear in KCET (Karnataka Examination Authority) or COMEDK UGET.<br><br>"
            "<b>2. National Level Admissions (NITs, IIITs, CFTIs):</b><br>"
            "• Minimum <b>75% marks</b> in Class 12 (or top 20 percentile in board) and qualified JEE Main (65% for SC/ST/PwD).<br><br>"
            "<b>3. IIT Admissions:</b><br>"
            "• Qualified JEE Main and secured a qualifying rank in JEE Advanced."
        )
    },
    {
        "intent": "general_courses",
        "token_sets": [
            {"courses", "offer"}, {"courses", "available"}, {"available", "courses"},
            {"engineering", "branches"}, {"branches", "available"}, {"btech", "programs"},
            {"specializations"}, {"engineering", "streams"}, {"streams", "choose"},
            {"available", "branches"}, {"programs", "offered"}, {"streams"}, {"specialization"}
        ],
        "patterns": [
            "what courses do you offer", "which engineering branches are available",
            "list of all btech programs offered", "tell me about the available courses",
            "what specializations can i study in be", "which engineering streams can i choose from",
            "available courses", "available branches", "engineering branches", "btech programs",
            "specializations can i study", "engineering streams", "what courses do you offer"
        ],
        "response": (
            "📚 <b>Available Engineering Courses & Branches (B.Tech / B.E.):</b><br><br>"
            "Engineering colleges across Karnataka and India offer 4-year (8-semester) undergraduate degree programs across major streams:<br><br>"
            "• <b>Computer & IT Streams:</b> Computer Science & Engineering (CSE), Artificial Intelligence & Machine Learning (AIML), Data Science, Information Science & Engineering (ISE), Cybersecurity, IoT.<br>"
            "• <b>Electrical & Electronics Streams:</b> Electronics & Communication (ECE), Electrical & Electronics (EEE), Electronics & Telecommunication.<br>"
            "• <b>Mechanical & Core Streams:</b> Mechanical Engineering, Civil Engineering, Aerospace Engineering, Chemical Engineering, Mechatronics, Industrial Engineering.<br>"
            "• <b>Emerging & Specialized Streams:</b> Biotechnology, Biomedical Engineering, Robotics & Automation, Environmental Engineering.<br><br>"
            "💡 <i>Tip: You can ask about specific branches at any institution, e.g., 'Courses at IIT Madras' or 'Branches at RVCE'.</i>"
        )
    },
    {
        "intent": "admission_kcet",
        "token_sets": [
            {"kcet", "admission"}, {"admission", "kcet"}, {"kcet", "procedure"},
            {"kcet", "process"}, {"kcet", "apply"}, {"admission", "procedure"},
            {"admission", "process"}, {"how", "apply", "admission"}, {"how", "get", "admission"},
            {"kea", "counselling"}, {"counselling", "procedure"}, {"kcet", "allotment"},
            {"seat", "allotment"}, {"apply", "kcet"}, {"seats", "kcet"},
            {"cet", "admission"}, {"procedure", "cet"}, {"cet", "admissions"}
        ],
        "patterns": [
            "how does the kcet admission process work", "what are the steps to get admission through kcet",
            "explain the kea counselling procedure", "how to apply for engineering seats via kcet",
            "guide me through kcet seat allotment", "what is the procedure for cet admissions in karnataka",
            "kcet admission", "admission procedure in kcet", "kcet admission procedure",
            "kcet admission process", "how to apply for kcet", "admission procedure",
            "admission process", "how to apply for admission", "how do i apply for admission",
            "admissions in colleges karnataka", "kea counselling procedure", "kcet seat allotment"
        ],
        "response": (
            "📋 <b>Admission Procedure (KCET & General Engineering):</b><br><br>"
            "<b>For Karnataka State Admissions (KCET via KEA):</b><br>"
            "1. <b>Registration:</b> Apply online at Karnataka Examinations Authority: "
            "<a href='https://kea.kar.nic.in' target='_blank'>kea.kar.nic.in</a>.<br>"
            "2. <b>Entrance Exam:</b> Appear for KCET (Physics, Chemistry, Mathematics).<br>"
            "3. <b>Document Verification:</b> Attend offline/online verification and receive your secret verification key.<br>"
            "4. <b>Option Entry:</b> Fill and prioritize your preferred colleges and branches using official KEA College Codes.<br>"
            "5. <b>Seat Allotment:</b> Multiple rounds of allotment based on merit rank and category.<br>"
            "6. <b>Fee Payment & Reporting:</b> Pay fees online and report to the allotted college.<br><br>"
            "<b>For National / All-India Admissions:</b><br>"
            "• JEE Main $\\rightarrow$ JoSAA / CSAB counselling (NITs, IIITs, DTU).<br>"
            "• JEE Advanced $\\rightarrow$ JoSAA counselling (IITs).<br>"
            "• COMEDK UGET $\\rightarrow$ Consortium of Medical, Engineering and Dental Colleges of Karnataka."
        )
    },
    {
        "intent": "nit_home_state_quota",
        "token_sets": [
            {"home", "state", "quota"},
            {"home", "quota"},
            {"other", "state", "quota"},
            {"nit", "quota"}
        ],
        "patterns": [
            "home state quota", "other state quota", "nit home state quota",
            "what is home state quota", "home state quota in nits", "how does home state quota work"
        ],
        "response": (
            "🏛️ <b>NIT Quota Reservation System (JoSAA Counselling):</b><br><br>"
            "All National Institutes of Technology (NITs) allocate B.Tech seats according to two primary quotas:<br><br>"
            "1. <b>Home State (HS) Quota (50% of Seats):</b><br>"
            "• Reserved for candidates who completed Class 12 / qualifying examination from the State or Union Territory in which the NIT is located.<br>"
            "• Typically has a more relaxed cutoff rank in JEE Main compared to other states.<br><br>"
            "2. <b>Other State (OS) Quota (50% of Seats):</b><br>"
            "• Open on an All-India merit basis to candidates from all other states and UTs across India.<br><br>"
            "📌 <i>Example: At NITK Surathkal, 50% of seats are reserved for students with Karnataka state eligibility code, and 50% are open to students from the rest of India.</i><br><br>"
            "🌐 Check official JoSAA opening and closing ranks: <a href='https://josaa.nic.in' target='_blank'>josaa.nic.in</a>"
        )
    },
    {
        "intent": "help",
        "token_sets": [
            {"help"},
            {"what", "can", "do"},
            {"guide"}
        ],
        "patterns": [
            "help", "what can you do", "what can you tell me",
            "what do you know", "i need help", "guide me",
            "how can you help", "what questions", "what can i ask"
        ],
        "response": (
            "🤖 <b>I can help you with:</b><br><br>"
            "<b>🏫 Comprehensive College Database (100+ Premier Institutions):</b><br>"
            "• <b>All 23 IITs:</b> Bombay, Delhi, Madras, Kanpur, Kharagpur, Roorkee, etc.<br>"
            "• <b>All 31 NITs:</b> NIT Trichy, NITK Surathkal, NIT Warangal, VNIT, etc.<br>"
            "• <b>40+ Karnataka Engineering Colleges:</b> RVCE, BMSCE, MSRIT, PESU, UVCE, MITE Moodabidri, Sahyadri, NMAMIT Nitte, SJCE Mysuru, NIE, KLE Tech, etc.<br><br>"
            "<b>🔍 Powerful Queries & Features:</b><br>"
            "• <i>List all IITs</i> or <i>List all NITs</i><br>"
            "• <i>Colleges in Mangalore / Dakshina Kannada / Udupi</i><br>"
            "• <i>Colleges in Bangalore under KCET</i><br>"
            "• <i>KCET code for RVCE</i> or <i>KEA code of MITE</i><br>"
            "• <i>NIT Surathkal home state quota</i><br>"
            "• <i>Compare NITK and RVCE</i> or <i>Compare IIT Bombay and NIT Trichy</i><br><br>"
            "<b>📋 Admissions & Verification:</b><br>"
            "• <i>Admission procedure in KCET</i><br>"
            "• <i>Documents for verification KCET</i><br><br>"
            "Just type your question naturally! 😊"
        )
    },
    {
        "intent": "greetings",
        "token_sets": [
            {"hello"}, {"hi"}, {"hey"}, {"greetings"}, {"good", "morning"}, {"good", "evening"}
        ],
        "patterns": [
            "hello", "hi", "hey", "good morning", "good afternoon",
            "good evening", "howdy", "greetings", "hii", "helo"
        ],
        "response": (
            "👋 <b>Hello! Welcome to the Student Query Chatbot!</b><br><br>"
            "I now have verified data for <b>all 23 IITs, all 31 NITs, and 40+ premier Karnataka Engineering Colleges</b>!<br><br>"
            "You can ask me about:<br>"
            "📚 Courses &nbsp;|&nbsp; 💰 Fees &nbsp;|&nbsp; 📋 Admission &nbsp;|&nbsp; "
            "🎯 KEA Codes &nbsp;|&nbsp; 🏛️ Quotas &nbsp;|&nbsp; ⚖️ Comparisons<br><br>"
            "💡 <i>Try: 'List all IITs', 'Colleges in Mangalore', 'KCET code for RVCE', or type 'help'!</i>"
        )
    }
]

# ─────────────────────────────────────────────────────────────────────────────
# 5. FALLBACK RESPONSE & DISCLAIMER
# ─────────────────────────────────────────────────────────────────────────────
FALLBACK_RESPONSE = (
    "🤔 <b>Sorry, I didn't quite understand that.</b><br><br>"
    "Try asking:<br>"
    "• <i>Tell me about RVCE Bengaluru</i><br>"
    "• <i>Fees of MITE college</i><br>"
    "• <i>Colleges in Mangalore / Udupi</i><br>"
    "• <i>KCET code for RVCE</i><br>"
    "• <i>List all IITs</i> or <i>Top NITs</i><br>"
    "• <i>NIT Surathkal home state quota</i><br>"
    "• <i>Compare NITK and RVCE</i><br><br>"
    "Or type <b>'help'</b> to see everything I can answer. 😊"
)

DATA_NOTE = (
    "<br><br>"
    "<small>⚠️ <i>Data verified from official sources (Oct 2024). "
    "Fees, cutoffs, and procedures change annually — "
    "always confirm via the official college website before applying.</i></small>"
)

# ─────────────────────────────────────────────────────────────────────────────
# 6. HELPER: find_college() & find_two_colleges() (Ranked Matching)
# ─────────────────────────────────────────────────────────────────────────────
RESERVED_CATEGORY_TOKENS = {
    "iit", "iits", "nit", "nits", "iiit", "iiits", "cet", "kea",
    "exam", "exams", "college", "colleges", "engineering", "institutes",
    "university", "top", "list", "all", "which"
}

def _find_colleges_ranked(user_query, max_count=1):
    """
    Ranks matching colleges by confidence score and matched alias length.
    Prevents single-word category tokens ('iit', 'nit', 'nits') from falsely
    matching specific institutions (e.g. 'nits' matching NIT Silchar or 'nit' matching NITK).
    """
    clean_query = normalize_text(user_query)
    token_set = set(clean_query.split())

    candidates = []

    for college in COLLEGES:
        short_names = list(college.get("short_names", []))
        clean_full = re.sub(r'\(.*?\)', '', college.get("name", "")).split(',')[0].strip()
        if clean_full and clean_full.lower() not in [s.lower() for s in short_names]:
            short_names.append(clean_full)

        for name in short_names:
            c_name = normalize_text(name)
            c_tokens = set(c_name.split())
            pattern = r'(?:\b|^)' + re.escape(c_name) + r'(?:\b|$)'

            # 1. Exact phrase with word boundaries in query
            if re.search(pattern, clean_query):
                if c_name in RESERVED_CATEGORY_TOKENS:
                    continue
                score = 1.0 + (len(c_name) * 0.01)
                candidates.append((score, len(c_name), college))
                break

            # 2. Multi-token subset match (e.g. 'iit' and 'bombay')
            if len(c_tokens) > 1 and c_tokens.issubset(token_set):
                score = 0.95 + (len(c_name) * 0.01)
                candidates.append((score, len(c_name), college))
                break

            # 3. Single-word exact acronym match (e.g. 'rvce', 'mite', 'nitk', 'bmsce')
            if len(c_tokens) == 1:
                single_token = list(c_tokens)[0]
                if single_token in RESERVED_CATEGORY_TOKENS:
                    continue
                if single_token in token_set:
                    score = 0.90 + (len(single_token) * 0.01)
                    candidates.append((score, len(single_token), college))
                    break
                # 4. Fuzzy match for typos (e.g. 'surathkl' -> 'surathkal')
                # Never fuzzy match if user token is a reserved category word
                for u_token in token_set:
                    if u_token in RESERVED_CATEGORY_TOKENS:
                        continue
                    if len(u_token) >= 4 and len(single_token) >= 4:
                        ratio = SequenceMatcher(None, single_token, u_token).ratio()
                        if ratio >= 0.82:
                            score = ratio * 0.85
                            candidates.append((score, len(single_token), college))
                            break

    # Sort descending by score, then by match length
    candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)

    results = []
    seen = set()
    for _, _, c in candidates:
        if c["id"] not in seen:
            seen.add(c["id"])
            results.append(c)
            if len(results) >= max_count:
                break

    return results

def find_college(user_query, corrected_tokens=None, token_set=None):
    res = _find_colleges_ranked(user_query, max_count=1)
    return res[0] if res else None

def find_two_colleges(user_query, corrected_tokens=None, token_set=None):
    c1 = find_college(user_query)
    if not c1:
        return None, None

    # Identify which alias of c1 was matched in user_query
    clean = " " + re.sub(r"[^\w\s]", " ", user_query.lower()) + " "
    matched_alias = None
    for name in c1.get("short_names", []):
        norm = " " + re.sub(r"[^\w\s]", " ", name.lower()) + " "
        if norm in clean or re.search(r'\b' + re.escape(name.lower()) + r'\b', clean):
            matched_alias = name.lower()
            break

    if matched_alias:
        remaining = re.sub(r'\b' + re.escape(matched_alias) + r'\b', ' ', user_query, count=1, flags=re.IGNORECASE)
    else:
        # Fallback if matched via fuzzy typo
        remaining = user_query
        for t in user_query.split():
            for name in c1.get("short_names", []):
                if SequenceMatcher(None, name.lower(), t.lower()).ratio() >= 0.80:
                    remaining = re.sub(r'\b' + re.escape(t) + r'\b', ' ', remaining, count=1, flags=re.IGNORECASE)
                    break

    c2 = find_college(remaining)
    if c2 and c2["id"] == c1["id"]:
        c2 = None

    return c1, c2

# ─────────────────────────────────────────────────────────────────────────────
# 7. HELPER: detect_intent() Word-Order Independent (Bag-of-Words)
# ─────────────────────────────────────────────────────────────────────────────
COLLEGE_INTENT_TRIGGERS = {
    "kea_code": [
        {"kcet", "code"}, {"kea", "code"}, {"cet", "code"}, {"college", "code"},
        {"code", "for"}, {"code", "of"}
    ],
    "quota": [
        {"home", "state"}, {"other", "state"}, {"hs", "quota"}, {"os", "quota"},
        {"home", "state", "quota"}, {"quota", "system"}, {"state", "quota"}
    ],
    "fees": [
        {"fee"}, {"fees"}, {"cost"}, {"tuition"}, {"charges"}, {"charge"},
        {"how", "much"}, {"payment"}, {"fee", "structure"}
    ],
    "courses": [
        {"course"}, {"courses"}, {"branch"}, {"branches"}, {"program"}, {"programs"},
        {"btech"}, {"department"}, {"departments"}, {"specialization"}, {"what", "offer"}
    ],
    "admission": [
        {"admission"}, {"admissions"}, {"apply"}, {"application"}, {"enroll"},
        {"procedure"}, {"process"}, {"how", "join"}, {"how", "get"}
    ],
    "eligibility": [
        {"eligibility"}, {"eligible"}, {"marks"}, {"percentage"}, {"criteria"},
        {"qualification"}, {"cutoff"}, {"cutoffs"}, {"cut", "off"}, {"minimum", "marks"}
    ],
    "hostel": [
        {"hostel"}, {"accommodation"}, {"stay"}, {"residence"}, {"dorm"}, {"housing"}
    ],
    "placement": [
        {"placement"}, {"placements"}, {"package"}, {"salary"}, {"lpa"}, {"ctc"},
        {"recruit"}, {"recruiters"}, {"job"}, {"jobs"}, {"median"}
    ],
    "scholarship": [
        {"scholarship"}, {"scholarships"}, {"fellowship"}, {"stipend"}, {"financial", "aid"}
    ],
    "contact": [
        {"contact"}, {"phone"}, {"email"}, {"helpline"}, {"reach"}, {"call"}
    ],
    "address": [
        {"address"}, {"location"}, {"where", "is"}, {"located"}, {"directions"}
    ],
    "website": [
        {"website"}, {"url"}, {"site"}, {"official", "link"}, {"official", "site"}
    ],
    "entrance_exam": [
        {"entrance", "exam"}, {"entrance", "test"}, {"exam"}, {"exams"},
        {"accepted", "exam"}, {"which", "exam"}, {"what", "exam"}
    ]
}

def detect_intent(cleaned_message, token_set=None):
    """
    Detects topic of enquiry using token set (Bag-of-Words) matching.
    Word order does not matter: 'fees of rvce' and 'rvce fees' both detect 'fees'.
    """
    if token_set is None:
        token_set = set(cleaned_message.split())

    # Compound queries or general profile inquiries resolve to overview
    if "famous" in token_set:
        return "overview"
    if ({"located", "location", "where"} & token_set) and ({"affiliated", "affiliation", "university"} & token_set):
        return "overview"
    if ({"admission", "apply", "join"} & token_set) and ({"course", "courses", "branch", "branches"} & token_set):
        return "overview"
    if {"how", "can", "join"}.issubset(token_set) and not ({"process", "procedure", "steps", "application"} & token_set):
        return "overview"

    for intent, trigger_sets in COLLEGE_INTENT_TRIGGERS.items():
        for t_set in trigger_sets:
            if t_set.issubset(token_set):
                return intent
            phrase = " ".join(t_set)
            if re.search(r'\b' + re.escape(phrase) + r'\b', cleaned_message):
                return intent

    return "overview"

# ─────────────────────────────────────────────────────────────────────────────
# 8. QUERY TYPE DETECTORS
# ─────────────────────────────────────────────────────────────────────────────
def is_compare_query(cleaned_message, token_set=None):
    """Detects if user asks for comparison."""
    if token_set is None:
        token_set = set(cleaned_message.split())
    compare_tokens = {"compare", "vs", "versus", "difference", "better"}
    if not compare_tokens.isdisjoint(token_set):
        return True
    return any(p in cleaned_message for p in ["difference between", "which is better"])

def is_filter_query(cleaned_message, token_set=None):
    """Detects if user asks to list or filter colleges by region, category, exam, or type."""
    if token_set is None:
        token_set = set(cleaned_message.split())

    # Direct category listing triggers
    if re.search(r'\b(all iits|list of iits|list iits|iits in india|show iits|top iits)\b', cleaned_message):
        return True
    if re.search(r'\b(all nits|list of nits|list nits|nits in india|show nits|top nits)\b', cleaned_message):
        return True
    if {"all", "list", "top"} & token_set and {"iits", "iit", "nits", "nit"} & token_set:
        return True

    # Regional / quality filter triggers
    filter_phrases = [
        "colleges in", "colleges at", "which colleges", "list colleges",
        "engineering colleges", "show colleges", "colleges that accept",
        "top colleges", "top colledges", "colleges accept", "best engineering colleges",
        "where should i study", "good engineering institutions", "top rated"
    ]
    if any(p in cleaned_message for p in filter_phrases):
        if ({"apply", "procedure", "process", "steps", "counselling", "counseling", "allotment"} & token_set) and not any(p in cleaned_message for p in ["which colleges", "list colleges", "colleges in"]):
            return False
        return True

    # Sub-region keywords in Karnataka
    karnataka_subregions = {
        "mangalore", "mangaluru", "udupi", "dakshina", "kannada", "coastal",
        "bangalore", "bengaluru", "mysore", "mysuru", "hubli", "hubballi",
        "dharwad", "belgaum", "belagavi", "north"
    }
    if {"college", "colleges", "engineering", "institutes"} & token_set and karnataka_subregions & token_set:
        return True

    # Non-filter intent tokens (procedure, documents, eligibility, timings) shouldn't trigger college list
    non_filter_intent_tokens = {
        "eligible", "eligibility", "qualification", "qualifications", "passing",
        "apply", "procedure", "process", "steps", "counselling", "counseling", "allotment",
        "document", "documents", "papers", "certificates", "certificate",
        "timings", "timing", "schedule", "timetable", "hours"
    }
    if non_filter_intent_tokens & token_set:
        return False

    # Token combination: (college/colleges/engineering) + (state or exam)
    has_college_word = bool({"college", "colleges", "engineering", "institutes"} & token_set)
    has_region_or_exam = bool({
        "karnataka", "tamil", "nadu", "maharashtra", "delhi", "telangana", "kerala",
        "bengal", "kcet", "comedk", "jee", "viteee", "met", "wbjee", "vtu"
    } & token_set)

    return has_college_word and has_region_or_exam

# ─────────────────────────────────────────────────────────────────────────────
# 9. RESPONSE BUILDERS FOR COLLEGES
# ─────────────────────────────────────────────────────────────────────────────
def build_overview(college):
    c = college
    branches_list = c.get("btech_branches") or c.get("popular_branches") or []
    if isinstance(branches_list, list):
        branches_str = ", ".join(branches_list[:6])
        if len(branches_list) > 6:
            branches_str += f", ... (+{len(branches_list)-6} more)"
    else:
        branches_str = str(branches_list)

    kea_line = f"🎯 <b>KEA / KCET Code:</b> <span style='color:var(--accent-color, #2563eb); font-weight:bold;'>{c['kea_code']}</span><br>" if c.get("kea_code") else ""
    exams = c.get("entrance_exams") or [c.get("admission_channel", "Not verified")]
    exams_str = ", ".join(exams) if isinstance(exams, list) else str(exams)

    return (
        f"🎓 <b>{c['name']}</b><br><br>"
        f"🌐 <b>Website:</b> <a href='{c.get('official_website','#')}' target='_blank'>"
        f"{c.get('official_website','Not available')}</a><br>"
        f"📍 <b>Location:</b> {c.get('city','')}, {c.get('state','')}<br>"
        f"{kea_line}"
        f"🏛️ <b>Type:</b> {c.get('type', c.get('category', 'Engineering Institution'))}<br>"
        f"📅 <b>Established:</b> {c.get('established','Not verified')}<br><br>"
        f"📚 <b>B.Tech Branches (sample):</b><br>{branches_str}<br><br>"
        f"📋 <b>Admission via:</b> {exams_str}<br><br>"
        f"💡 Ask me about: <i>fees, courses, admission, hostel, placement, "
        f"scholarships, contact</i> at <b>{c.get('short_names',[c['name']])[0].upper()}</b>"
        f"{DATA_NOTE}"
    )

def build_courses(college):
    c = college
    branches = c.get("btech_branches") or c.get("popular_branches") or []
    if isinstance(branches, list) and branches:
        branches_html = "".join(f"• {b}<br>" for b in branches)
    else:
        branches_html = f"• {branches}<br>"

    duration = c.get("course_duration_btech", c.get("course_duration_ug", "4 Years (8 Semesters)"))

    return (
        f"📚 <b>Courses at {c['name']}</b><br><br>"
        f"<b>🔧 B.Tech Branches ({duration}):</b><br>"
        f"{branches_html}"
        f"<br>🌐 <a href='{c.get('official_website','#')}' target='_blank'>Official Website</a>"
        f"{DATA_NOTE}"
    )

def build_fees(college):
    c = college
    fees = c.get("fees") or c.get("approx_fee") or {}
    if not fees:
        return f"💰 Fee details for <b>{c['name']}</b> are not verified.<br>Please check: <a href='{c.get('official_website','#')}' target='_blank'>{c.get('official_website','')}</a>"

    lines = [f"💰 <b>Fee Information — {c['name']}</b><br><br>"]
    for key, value in fees.items():
        if key == "source_url":
            lines.append(f"🌐 <b>Source:</b> <a href='{value}' target='_blank'>{value}</a><br>")
        elif key == "last_verified":
            lines.append(f"📅 <b>Last verified:</b> {value}<br>")
        elif key == "note":
            lines.append(f"📌 <i>{value}</i><br><br>")
        else:
            label = key.replace("_", " ").title()
            lines.append(f"• <b>{label}:</b> {value}<br>")

    lines.append(DATA_NOTE)
    return "".join(lines)

def build_kea_code(college):
    c = college
    code = c.get("kea_code")
    if not code:
        category = c.get("category", "")
        if category == "IIT":
            return (
                f"ℹ️ <b>{c['name']}</b> is an IIT. It does not participate in KCET / KEA.<br>"
                f"Admissions are handled exclusively via <b>JEE Advanced & JoSAA Counselling</b>.<br>"
                f"🌐 <a href='{c.get('official_website','#')}' target='_blank'>Official Website</a>"
            )
        elif category == "NIT":
            return (
                f"ℹ️ <b>{c['name']}</b> is an NIT. Admissions are through <b>JEE Main & JoSAA Counselling</b> (50% Home State Quota + 50% Other State Quota), not KCET.<br>"
                f"🌐 <a href='{c.get('official_website','#')}' target='_blank'>Official Website</a>"
            )
        else:
            return f"🎯 KEA code for <b>{c['name']}</b>: Check official portal at <a href='https://kea.kar.nic.in' target='_blank'>kea.kar.nic.in</a>."

    return (
        f"🎯 <b>KEA / KCET Code — {c['name']}</b><br><br>"
        f"• <b>Official KEA CET Code:</b> <span style='font-size:1.25em; font-weight:bold; color:var(--accent-color, #2563eb);'>{code}</span><br>"
        f"• <b>Institution:</b> {c['name']}<br>"
        f"• <b>Location:</b> {c.get('city')}, {c.get('state')}<br>"
        f"• <b>Admission via:</b> {', '.join(c.get('entrance_exams', ['KCET']))}<br><br>"
        f"📌 <i>Use this code during KCET Option Entry on the official KEA portal:</i> "
        f"<a href='https://kea.kar.nic.in' target='_blank'>kea.kar.nic.in</a>"
        f"{DATA_NOTE}"
    )

def build_quota(college):
    c = college
    if c.get("category") == "NIT" or "home_state_quota" in c:
        hs_info = c.get("home_state_quota", "50% Home State Quota (HS) and 50% Other State Quota (OS) via JEE Main.")
        return (
            f"🏛️ <b>Home State & Other State Quota — {c['name']}</b><br><br>"
            f"• <b>Quota Policy:</b> {hs_info}<br><br>"
            f"• <b>Eligibility for Home State:</b> Candidates who completed Class 12 from the state/UT where the NIT is located.<br>"
            f"• <b>Allotment Authority:</b> JoSAA (Joint Seat Allocation Authority) & CSAB Special Rounds.<br>"
            f"• <b>Qualifying Exam:</b> JEE Main.<br><br>"
            f"🌐 <b>Official Admissions Page:</b> <a href='{c.get('admissions_page', c.get('official_website', '#'))}' target='_blank'>Click here</a>"
            f"{DATA_NOTE}"
        )
    else:
        return (
            f"ℹ️ <b>Admission Quota — {c['name']}</b><br><br>"
            f"• <b>State / Govt Quota:</b> Admissions conducted through state counselling (e.g. KCET for Karnataka candidates).<br>"
            f"• <b>All-India / Management Quota:</b> Admissions via exams like COMEDK UGET or institutional entrance tests.<br><br>"
            f"🌐 <b>Official Page:</b> <a href='{c.get('official_website', '#')}' target='_blank'>{c.get('official_website')}</a>"
            f"{DATA_NOTE}"
        )

def build_admission(college):
    c = college
    exams = c.get("entrance_exams") or [c.get("admission_channel", "Not verified")]
    exams_str = ", ".join(exams) if isinstance(exams, list) else str(exams)
    process = c.get("admission_process") or c.get("admission_channel", "Not verified")

    hs_note = ""
    if c.get("home_state_quota"):
        hs_note = f"<br><br>🏛️ <b>Quota System:</b> {c['home_state_quota']}"

    return (
        f"📋 <b>Admission Process — {c['name']}</b><br><br>"
        f"<b>Entrance Exam(s):</b> {exams_str}<br><br>"
        f"<b>Process:</b><br>{process}"
        f"{hs_note}<br><br>"
        f"🌐 <b>Official Admissions Page:</b> "
        f"<a href='{c.get('admissions_page', c.get('official_website','#'))}' target='_blank'>"
        f"Click here</a>"
        f"{DATA_NOTE}"
    )

def build_eligibility(college):
    c = college
    elig = c.get("eligibility_btech") or c.get("eligibility_ug")
    if not elig:
        category = c.get("category", "")
        if category == "IIT":
            elig = "Passed Class 12 (or equivalent) with Physics, Chemistry, and Mathematics. Qualified JEE Main and secured a qualifying rank in JEE Advanced."
        elif category == "NIT":
            elig = "Passed Class 12 with Physics, Mathematics, and Chemistry/Bio with minimum 75% aggregate (65% for SC/ST/PwD) or top 20 percentile in board; qualified JEE Main."
        else:
            elig = "Passed 2nd PUC / 12th standard with Physics and Mathematics along with Chemistry/Bio/Computer Science with minimum 45% aggregate marks (40% for SC/ST/OBC category Karnataka candidates); appeared in KCET or COMEDK UGET."

    return (
        f"✅ <b>Eligibility — {c['name']}</b><br><br>"
        f"{elig}<br><br>"
        f"🌐 <b>Official Page:</b> "
        f"<a href='{c.get('admissions_page', c.get('official_website','#'))}' target='_blank'>"
        f"Admissions Info</a>"
        f"{DATA_NOTE}"
    )

def build_hostel(college):
    c = college
    hostel_info = c.get("hostel", "Not verified")
    fees_dict = c.get("fees") or c.get("approx_fee") or {}
    hostel_fees = fees_dict.get("hostel_annual_approx") or fees_dict.get("hostel_per_semester") or "Check official website"

    return (
        f"🏠 <b>Hostel / Accommodation — {c['name']}</b><br><br>"
        f"{hostel_info}<br><br>"
        f"<b>Approx. Hostel Fee:</b> {hostel_fees}<br><br>"
        f"🌐 <b>Official Website:</b> "
        f"<a href='{c.get('official_website','#')}' target='_blank'>"
        f"{c.get('official_website','')}</a>"
        f"{DATA_NOTE}"
    )

def build_placement(college):
    c = college
    p = c.get("placements")
    if isinstance(p, dict):
        note = p.get("note", "Placement data verified on official portal.")
        page = p.get("placement_page", c.get("official_website", "#"))
    elif isinstance(p, str):
        note = p
        page = c.get("official_website", "#")
    else:
        note = "Placement information available on official portal."
        page = c.get("official_website", "#")

    return (
        f"💼 <b>Placements — {c['name']}</b><br><br>"
        f"{note}<br><br>"
        f"🌐 <b>Official Placement Page:</b> "
        f"<a href='{page}' target='_blank'>Click here</a><br><br>"
        f"⚠️ <i>Placement package figures vary by branch and year. Always check official annual reports.</i>"
        f"{DATA_NOTE}"
    )

def build_scholarship(college):
    c = college
    return (
        f"🏅 <b>Scholarships — {c['name']}</b><br><br>"
        f"{c.get('scholarships', 'Central and State Government scholarships, merit-cum-means assistance, and fee concessions apply. Check official website.')}<br><br>"
        f"🌐 <b>Official Website:</b> "
        f"<a href='{c.get('official_website','#')}' target='_blank'>"
        f"{c.get('official_website','')}</a>"
        f"{DATA_NOTE}"
    )

def build_contact(college):
    c = college
    return (
        f"📞 <b>Contact — {c['name']}</b><br><br>"
        f"• <b>Phone:</b> {c.get('contact_phone','Check official portal')}<br>"
        f"• <b>Email:</b> {c.get('contact_email','Check official portal')}<br>"
        f"• <b>Website:</b> <a href='{c.get('official_website','#')}' target='_blank'>"
        f"{c.get('official_website','')}</a><br>"
        f"• <b>Admissions Page:</b> "
        f"<a href='{c.get('admissions_page', c.get('official_website','#'))}' target='_blank'>"
        f"Click here</a>"
        f"{DATA_NOTE}"
    )

def build_address(college):
    c = college
    loc = c.get("location") or c.get("address", "Not verified")
    return (
        f"📍 <b>Address — {c['name']}</b><br><br>"
        f"{loc}<br><br>"
        f"🌐 <a href='{c.get('official_website','#')}' target='_blank'>Official Website</a>"
        f"{DATA_NOTE}"
    )

def build_website(college):
    c = college
    return (
        f"🌐 <b>Official Links — {c['name']}</b><br><br>"
        f"• <b>Main Website:</b> <a href='{c.get('official_website','#')}' target='_blank'>"
        f"{c.get('official_website','Not available')}</a><br>"
        f"• <b>Admissions Page:</b> "
        f"<a href='{c.get('admissions_page','#')}' target='_blank'>"
        f"{c.get('admissions_page','Not available')}</a>"
        f"{DATA_NOTE}"
    )

def build_entrance_exam(college):
    c = college
    exams = c.get("entrance_exams") or [c.get("admission_channel", "Not verified")]
    exams_html = "".join(f"• {e}<br>" for e in exams)
    process = c.get("admission_process") or c.get("admission_channel", "Not verified")
    return (
        f"📝 <b>Entrance Exams Accepted — {c['name']}</b><br><br>"
        f"{exams_html}<br>"
        f"<b>Admission Process:</b><br>{process}<br><br>"
        f"🌐 <a href='{c.get('admissions_page', c.get('official_website','#'))}' target='_blank'>"
        f"Official Admissions Page</a>"
        f"{DATA_NOTE}"
    )

INTENT_BUILDERS = {
    "overview":      build_overview,
    "courses":       build_courses,
    "fees":          build_fees,
    "kea_code":      build_kea_code,
    "quota":         build_quota,
    "admission":     build_admission,
    "eligibility":   build_eligibility,
    "hostel":        build_hostel,
    "placement":     build_placement,
    "scholarship":   build_scholarship,
    "contact":       build_contact,
    "address":       build_address,
    "website":       build_website,
    "entrance_exam": build_entrance_exam,
}

# ─────────────────────────────────────────────────────────────────────────────
# 10. COMPARISON BUILDER
# ─────────────────────────────────────────────────────────────────────────────
def build_comparison(college1, college2, intent="overview"):
    c1, c2 = college1, college2

    def get_fees_str(college):
        f = college.get("fees") or college.get("approx_fee") or {}
        return (f.get("tuition_per_semester_general") or
                f.get("tuition_annual_approx") or
                f.get("kcet_govt_quota") or
                f.get("comedk_quota") or
                f.get("tuition_comedk_annual_approx") or
                f.get("tuition_cat1_group_a_approx") or "Not verified")

    def get_exams_str(college):
        exams = college.get("entrance_exams") or [college.get("admission_channel", "N/A")]
        if isinstance(exams, list):
            return ", ".join(exams[:2])
        return str(exams)[:30]

    comparison_data = [
        ("Type",           c1.get("type", c1.get("category","N/A")),  c2.get("type", c2.get("category","N/A"))),
        ("City / State",   f"{c1.get('city')}, {c1.get('state')}",
                           f"{c2.get('city')}, {c2.get('state')}"),
        ("Established",    str(c1.get("established","N/A")), str(c2.get("established","N/A"))),
        ("Entrance Exam",  get_exams_str(c1),                get_exams_str(c2)),
        ("Hostel",         str(c1.get("hostel","N/A"))[:55] + "...", str(c2.get("hostel","N/A"))[:55] + "..."),
        ("Approx. Fees",   get_fees_str(c1),                 get_fees_str(c2)),
    ]

    rows = ""
    for label, v1, v2 in comparison_data:
        rows += (
            f"<tr>"
            f"<td class='table-label'>{label}</td>"
            f"<td>{v1}</td>"
            f"<td>{v2}</td>"
            f"</tr>"
        )

    name1 = c1.get('short_names', [c1['name']])[0].upper()
    name2 = c2.get('short_names', [c2['name']])[0].upper()

    table = (
        f"<table class='comparison-table'>"
        f"<thead>"
        f"<tr>"
        f"<th>Criteria</th>"
        f"<th>{name1}</th>"
        f"<th>{name2}</th>"
        f"</tr>"
        f"</thead>"
        f"<tbody>{rows}</tbody>"
        f"</table>"
    )

    return (
        f"⚖️ <b>Comparison: {c1['name']} vs {c2['name']}</b><br><br>"
        f"{table}<br>"
        f"🌐 <b>Official Links:</b><br>"
        f"• <a href='{c1.get('official_website','#')}' target='_blank'>{c1['name']}</a><br>"
        f"• <a href='{c2.get('official_website','#')}' target='_blank'>{c2['name']}</a>"
        f"{DATA_NOTE}"
    )

# ─────────────────────────────────────────────────────────────────────────────
# 11. FILTER BUILDER: Category, Regional & Exam Filters
# ─────────────────────────────────────────────────────────────────────────────
def build_filtered_list(cleaned_message, token_set=None):
    if token_set is None:
        token_set = set(cleaned_message.split())

    # 1. Category Filters: All IITs
    if (re.search(r'\b(all iits|list of iits|list iits|iits in india|show iits|top iits)\b', cleaned_message) or
        ({"iit", "iits"} & token_set and {"all", "list", "top", "colleges"} & token_set)):
        matched = [c for c in COLLEGES if c.get("category") == "IIT" or "iit" in c.get("id", "")]
        items = ""
        for c in matched:
            items += (
                f"• <b>{c['name']}</b><br>"
                f"&nbsp;&nbsp;📍 {c.get('city')}, {c.get('state')} | 📅 Est. {c.get('established','N/A')} | 📝 JEE Advanced<br>"
                f"&nbsp;&nbsp;🌐 <a href='{c.get('official_website','#')}' target='_blank'>{c.get('official_website','')}</a><br><br>"
            )
        return (
            f"🏛️ <b>All 23 Indian Institutes of Technology (IITs)</b> ({len(matched)} institutions):<br><br>"
            f"{items}"
            f"<i>Ask me about any specific IIT for courses, fees, or cutoffs!</i>"
            f"{DATA_NOTE}"
        )

    # 2. Category Filters: All NITs
    if (re.search(r'\b(all nits|list of nits|list nits|nits in india|show nits|top nits)\b', cleaned_message) or
        ({"nit", "nits"} & token_set and {"all", "list", "top", "colleges"} & token_set)):
        matched = [c for c in COLLEGES if c.get("category") == "NIT" or "nit" in c.get("id", "") or c.get("id") == "iiest_shibpur"]
        items = ""
        for c in matched:
            items += (
                f"• <b>{c['name']}</b><br>"
                f"&nbsp;&nbsp;📍 {c.get('city')}, {c.get('state')} | 🏛️ 50% Home State Quota | 📝 JEE Main<br>"
                f"&nbsp;&nbsp;🌐 <a href='{c.get('official_website','#')}' target='_blank'>{c.get('official_website','')}</a><br><br>"
            )
        return (
            f"🏛️ <b>All 31 National Institutes of Technology (NITs) + IIEST Shibpur</b> ({len(matched)} institutions):<br><br>"
            f"{items}"
            f"<i>Ask me about Home State quotas, fees, or popular branches at any NIT!</i>"
            f"{DATA_NOTE}"
        )

    # 3. Sub-Region Filters in Karnataka
    coastal_kw = {"mangalore", "mangaluru", "udupi", "moodabidri", "moodbidri", "surathkal", "dakshina", "kannada", "coastal"}
    bangalore_kw = {"bangalore", "bengaluru"}
    mysore_kw = {"mysore", "mysuru", "mandya", "hassan"}
    north_kw = {"hubli", "hubballi", "dharwad", "belgaum", "belagavi", "bagalkot", "kalaburagi", "gulbarga", "davanagere", "davangere", "tumkur", "tumakuru", "north"}

    matched = []
    region_title = ""

    if coastal_kw & token_set or any(k in cleaned_message for k in ["dakshina kannada", "coastal karnataka"]):
        matched = [c for c in COLLEGES if c.get("region") == "Coastal Karnataka" or
                   c.get("district") in ["Dakshina Kannada", "Udupi"] or
                   any(k in c.get("city", "").lower() for k in ["mangal", "surath", "mood", "udupi", "puttur", "nitte", "bantakal"])]
        region_title = "Coastal Karnataka (Dakshina Kannada & Udupi)"

    elif bangalore_kw & token_set:
        matched = [c for c in COLLEGES if c.get("region") == "Bengaluru Region" or
                   "bengaluru" in c.get("city", "").lower() or "bangalore" in c.get("city", "").lower()]
        region_title = "Bengaluru Region"

    elif mysore_kw & token_set:
        matched = [c for c in COLLEGES if c.get("region") == "Mysuru & South Karnataka" or
                   any(k in c.get("city", "").lower() for k in ["mysur", "mandya", "hassan"])]
        region_title = "Mysuru & South Karnataka"

    elif north_kw & token_set or "north karnataka" in cleaned_message:
        matched = [c for c in COLLEGES if c.get("region") == "Central & North Karnataka" or
                   any(k in c.get("city", "").lower() for k in ["hub", "dharwad", "belga", "bagalkot", "kalaburagi", "gulbarga", "davang", "davanag", "tumkur", "tumakuru", "ballari"])]
        region_title = "Central & North Karnataka"

    if matched:
        items = ""
        for c in matched:
            kea_str = f"🎯 KEA: <b>{c['kea_code']}</b> | " if c.get("kea_code") else ""
            exams_str = ", ".join((c.get("entrance_exams") or ["KCET"])[:2])
            items += (
                f"• <b>{c['name']}</b><br>"
                f"&nbsp;&nbsp;📍 {c.get('city')}, {c.get('state')} | {kea_str}📝 {exams_str}<br>"
                f"&nbsp;&nbsp;🌐 <a href='{c.get('official_website','#')}' target='_blank'>{c.get('official_website','')}</a><br><br>"
            )
        return (
            f"🌊 <b>Engineering Colleges in {region_title}</b> ({len(matched)} found):<br><br>"
            f"{items}"
            f"<i>Ask me about fees, KEA codes, or admission procedures for any college!</i>"
            f"{DATA_NOTE}"
        )

    # 4. State & Exam Filters
    state_map = {
        "karnataka": "Karnataka",
        "vtu": "Karnataka",
        "tamil": "Tamil Nadu",
        "nadu": "Tamil Nadu",
        "chennai": "Tamil Nadu",
        "maharashtra": "Maharashtra",
        "mumbai": "Maharashtra",
        "pune": "Maharashtra",
        "delhi": "Delhi",
        "telangana": "Telangana",
        "hyderabad": "Telangana",
        "kerala": "Kerala",
        "bengal": "West Bengal",
        "kolkata": "West Bengal",
        "uttar": "Uttar Pradesh",
        "kanpur": "Uttar Pradesh",
        "gujarat": "Gujarat",
        "rajasthan": "Rajasthan"
    }
    target_state = None
    for kw, st in state_map.items():
        if kw in token_set or kw in cleaned_message:
            target_state = st
            break

    target_type = None
    if "government" in token_set or "govt" in token_set:
        target_type = "Government"
    elif "private" in token_set:
        target_type = "Private"

    exam_map = {
        "jee main": "JEE Main",
        "jee advanced": "JEE Advanced",
        "kcet": "KCET",
        "comedk": "COMEDK",
        "viteee": "VITEEE",
        "wbjee": "WBJEE",
        "met": "MET",
        "pessat": "PESSAT"
    }
    exam_filter = None
    for kw, ex in exam_map.items():
        if kw in cleaned_message:
            exam_filter = ex
            break
    if not exam_filter:
        for kw in ["kcet", "comedk", "viteee", "wbjee", "met", "pessat"]:
            if kw in token_set:
                exam_filter = exam_map.get(kw)
                break

    matched = []
    for c in COLLEGES:
        match = True
        if target_state and c.get("state") != target_state:
            match = False
        if target_type and target_type.lower() not in (c.get("type", "") + c.get("category", "")).lower():
            match = False
        if exam_filter:
            exams = [e.lower() for e in (c.get("entrance_exams") or [c.get("admission_channel", "")])]
            if not any(exam_filter.lower() in e for e in exams):
                match = False
        if match:
            matched.append(c)

    if not matched:
        return (
            "🔍 <b>No colleges found</b> matching your criteria in our current dataset.<br><br>"
            "Try: <i>Colleges in Karnataka</i>, <i>Colleges in Mangalore</i>, or "
            "<i>Which colleges accept JEE Main?</i>"
        )

    items = ""
    for c in matched:
        kea_str = f"🎯 KEA: <b>{c['kea_code']}</b> | " if c.get("kea_code") else ""
        exams_str = ", ".join((c.get("entrance_exams") or ["N/A"])[:2])
        items += (
            f"• <b>{c['name']}</b><br>"
            f"&nbsp;&nbsp;📍 {c.get('city')}, {c.get('state')} | {kea_str}📝 {exams_str}<br>"
            f"&nbsp;&nbsp;🌐 <a href='{c.get('official_website','#')}' target='_blank'>{c.get('official_website','')}</a><br><br>"
        )

    filter_desc = ""
    if target_state:
        filter_desc += f" in <b>{target_state}</b>"
    if target_type:
        filter_desc += f" of type <b>{target_type}</b>"
    if exam_filter:
        filter_desc += f" accepting <b>{exam_filter}</b>"

    return (
        f"🔍 <b>Engineering Colleges{filter_desc}</b> ({len(matched)} found):<br><br>"
        f"{items}"
        f"<i>Ask me about any specific college for details on fees, admission, etc.</i>"
        f"{DATA_NOTE}"
    )

# ─────────────────────────────────────────────────────────────────────────────
# 12. MASTER get_response() with Spelling Correction & Multi-Entity Routing
# ─────────────────────────────────────────────────────────────────────────────
def get_response(user_message):
    """
    Main dialogue router:
      1. Empty check
      2. Spell-correct and extract token sets via difflib
      3. Comparison query check (word-order independent)
      4. List / Regional / Exam / Category filter check
      5. Specific college query check (with intent: fees, courses, kea_code, quota, etc.)
      6. General KNOWLEDGE_BASE scoring via token sets and SequenceMatcher
      7. Return winning response or friendly fallback
    """
    if not user_message or not user_message.strip():
        return "⚠️ Please type a question first! I'm here to help. 😊"

    # Preprocess & correct spelling using difflib
    corrected_msg, tokens, token_set = preprocess_query(user_message)

    # ── 1. Comparison Query Check ─────────────────────────────────────────────
    if is_compare_query(corrected_msg, token_set):
        c1, c2 = find_two_colleges(corrected_msg, tokens, token_set)
        if c1 and c2:
            intent = detect_intent(corrected_msg, token_set)
            return build_comparison(c1, c2, intent)
        elif c1:
            return (
                f"⚖️ I found <b>{c1['name']}</b> but couldn't identify the second college.<br>"
                f"Please mention both college names, e.g., "
                f"<i>Compare NITK and RVCE</i> or <i>Compare IIT Bombay and NIT Trichy</i>"
            )
        else:
            return (
                "⚖️ To compare colleges, please mention both names, e.g.,<br>"
                "<i>Compare IIT Madras and NIT Trichy</i>"
            )

    # ── 2. Specific College Query Check ───────────────────────────────────────
    # If a specific college is identified, answer for that college directly!
    # (Except when user is asking for general list like 'list all iits' or 'colleges in karnataka')
    college = find_college(corrected_msg, tokens, token_set)
    is_explicit_broad_list = bool(re.search(r'\b(all iits|list of iits|list iits|all nits|list of nits|list nits|which colleges|colleges in|vtu and autonomous|vtu engineering colleges|vtu colleges|recommend.*colleges|suggest.*colleges)\b', corrected_msg))
    if college and not is_explicit_broad_list:
        intent = detect_intent(corrected_msg, token_set)
        builder = INTENT_BUILDERS.get(intent, build_overview)
        return builder(college)

    # ── 3. Filter / Regional / Category Listing Check ─────────────────────────
    if is_filter_query(corrected_msg, token_set):
        if not ({"code", "kcet code", "kea code"} & token_set or "kcet code" in corrected_msg or "kea code" in corrected_msg):
            return build_filtered_list(corrected_msg, token_set)

    # ── 4. Fallback College Check (if bypassed by filter) ─────────────────────
    if college:
        intent = detect_intent(corrected_msg, token_set)
        builder = INTENT_BUILDERS.get(intent, build_overview)
        return builder(college)

    # ── 5. General KNOWLEDGE_BASE Matching (Token Set + SequenceMatcher) ──────
    best_match = None
    best_score = 0.0

    for entry in KNOWLEDGE_BASE:
        # A) Token set subset check (word-order independent)
        for t_set in entry.get("token_sets", []):
            if t_set.issubset(token_set):
                score = 0.95 + (len(t_set) * 0.01)
                if score > best_score:
                    best_score = score
                    best_match = entry

        # B) Pattern match with word boundary check
        for pattern in entry.get("patterns", []):
            p_clean = normalize_text(pattern)
            pattern_regex = r'(?:\b|^)' + re.escape(p_clean) + r'(?:\b|$)'
            if re.search(pattern_regex, corrected_msg):
                score = 0.92
                if score > best_score:
                    best_score = score
                    best_match = entry
                break

            ratio = SequenceMatcher(None, corrected_msg, p_clean).ratio()
            if ratio > best_score:
                best_score = ratio
                best_match = entry

    # High confidence threshold: >= 0.70 required to trigger intent
    if best_match and best_score >= 0.70:
        return best_match["response"]

    # ── 6. Fallback Response ──────────────────────────────────────────────────
    return FALLBACK_RESPONSE
