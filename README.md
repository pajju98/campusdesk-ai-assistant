# 🎓 CampusDesk AI — Student Query Chatbot (Mega India Edition)

A high-performance, beginner-friendly, web-based Student Query Chatbot supporting **100+ premier Indian engineering institutions** with verified official data, nationwide filters, regional Karnataka classifications, official KEA/KCET codes, JoSAA Home State quota insights, side-by-side comparison tables, and `difflib` fuzzy spell correction.

---

## 📖 Project Overview

This chatbot answers real questions from students planning engineering admissions across India. It provides verified facts about courses, fees, admission procedures, eligibility, entrance exams, hostels, placements, official KEA codes, JoSAA quotas, and college comparisons without relying on paid APIs or external AI services.

Built using **Python (Flask)** on the backend and modern **HTML/CSS/JavaScript** on the frontend, it uses a modular multi-dataset JSON architecture and token-set / pattern-matching NLP with standard library `difflib` fuzzy matching.

---

## 🏫 Comprehensive Institution Coverage (100+ Institutions)

### 1. All 23 Indian Institutes of Technology (IITs) — `backend/data/iits.json`
- **Established IITs:** IIT Bombay, IIT Delhi, IIT Madras, IIT Kanpur, IIT Kharagpur, IIT Roorkee, IIT Guwahati, IIT (BHU) Varanasi, IIT (ISM) Dhanbad
- **Modern IITs:** IIT Hyderabad, IIT Indore, IIT Bhubaneswar, IIT Gandhinagar, IIT Ropar, IIT Patna, IIT Mandi, IIT Jodhpur
- **Third Generation IITs:** IIT Tirupati, IIT Palakkad, IIT Goa, IIT Dharwad, IIT Bhilai, IIT Jammu
- *Admission Channel:* JEE Advanced through JoSAA counselling.

### 2. All 31 National Institutes of Technology (NITs) + IIEST Shibpur — `backend/data/nits.json`
- **Top NITs:** NIT Trichy, NITK Surathkal, NIT Warangal, NIT Rourkela, VNIT Nagpur, MNIT Jaipur, MNNIT Allahabad, NIT Calicut, NIT Silchar, NIT Durgapur, NIT Kurukshetra, SVNIT Surat, MANIT Bhopal, NIT Jalandhar, NIT Jamshedpur, NIT Patna, NIT Raipur, NIT Hamirpur, etc.
- **North-East & Hill NITs:** NIT Meghalaya, NIT Agartala, NIT Uttarakhand, NIT Arunachal Pradesh, NIT Manipur, NIT Mizoram, NIT Nagaland, NIT Sikkim, NIT Srinagar.
- **UT & Newer NITs:** NIT Delhi, NIT Goa, NIT Puducherry, NIT Andhra Pradesh.
- **IIEST Shibpur:** Indian Institute of Engineering Science and Technology (Howrah, West Bengal).
- *Admission Channel:* JEE Main through JoSAA / CSAB counselling with 50% Home State (HS) Quota and 50% Other State (OS) Quota.

### 3. Major Karnataka Engineering Institutions (4 Regions) — `backend/data/karnataka_engineering.json`
- **Bengaluru Region:**
  - RVCE (KEA Code `E005`), BMSCE (`E006`), MSRIT (`E007`), UVCE (`E001`), PESU (`E013`), DSCE (`E010`), BIT (`E008`), Sir MVIT (`E012`), BMSIT (`E092`), RNSIT (`E094`), CMRIT (`E097`), NHCE (`E109`), Oxford (`E099`), MVJCE (`E016`), NMIT (`E108`).
- **Coastal Karnataka (Dakshina Kannada & Udupi):**
  - NITK Surathkal, MITE Moodabidri (`E142`), NMAMIT Nitte (`E017`), Sahyadri Mangaluru (`E143`), SJEC Vamanjoor (`E114`), Canara Engineering (`E111`), AIET Moodabidri (`E138`), YIT Moodabidri (`E148`), Bearys (`E158`), VCET Puttur (`E112`), SMVITM Bantakal (`E174`), MIT Manipal (MAHE).
- **Mysuru & South Karnataka:**
  - SJCE / JSS STU (`E003`), NIE Mysuru (`E004`), VVCE Mysuru (`E081`), PESCE Mandya (`E002`), MCE Hassan (`E014`).
- **Central & North Karnataka:**
  - KLE Tech Hubballi (`E015`), SDMCET Dharwad (`E025`), KLS GIT Belagavi (`E022`), BEC Bagalkot (`E021`), SIT Tumakuru (`E011`), PDA Kalaburagi (`E020`), UBDT Davanagere (`E027`), BIET Davanagere (`E026`), BLDEA Vijayapura (`E024`), RYMEC Ballari (`E023`).

---

## ✨ Key Features

- 🏛️ **All 23 IITs & All 31 NITs:** Complete information on B.Tech branches, tuition fees, hostels, and official portals.
- 🎯 **Official KEA / KCET Code Lookups:** Instant retrieval of KEA Option Entry codes (e.g., `kcet code for rvce` $\rightarrow$ `E005`, `kea code for mite` $\rightarrow$ `E142`).
- 🏛️ **NIT Quota Guidance:** Detailed explanation of the 50% Home State (HS) Quota and 50% Other State (OS) Quota through JoSAA.
- 🌊 **Karnataka Regional Filtering:** Filter institutions by region (e.g., `Engineering colleges in Mangalore`, `Colleges in Udupi`, `Colleges in Bangalore under KCET`, `Colleges in Mysuru`, `Colleges in Hubli`).
- ⚖️ **Cross-Institution Comparisons:** Compare any two institutions side-by-side (e.g., `Compare NITK and RVCE`, `Compare IIT Bombay and NIT Trichy`).
- 🧠 **Fuzzy Matching & Typo Tolerance:** Standard library `difflib` spell correction handles student misspellings gracefully (e.g., `"feez" -> "fees"`, `"admisson" -> "admission"`, `"iit bomby" -> "IIT Bombay"`).
- 🔄 **Word-Order Independence:** Bag-of-words / token-set parsing ensures questions work in any order (e.g., `"rvce fees structure btech"` and `"btech fees in rvce"` return identical, accurate results).
- 🌓 **Dual Theme System (White Theme & Black Theme):** Single-click theme toggle persisting across reloads via `localStorage`.
- 🛡️ **Zero Hallucination Policy:** Sourced facts with official verification timestamps and URLs.

---

## 📁 Project Architecture & Data Modularization

```
Chatbot_Edu/
├── backend/
│   ├── data/
│   │   ├── colleges.json           ← Base verified premier colleges across India
│   │   ├── iits.json               ← All 23 Indian Institutes of Technology
│   │   ├── karnataka_engineering.json ← 40+ premier Karnataka institutions categorized by 4 regions
│   │   └── nits.json               ← All 31 National Institutes of Technology + IIEST Shibpur
│   ├── app.py                      ← Flask web server and /chat, /api/chat API endpoints
│   └── chatbot.py                  ← Multi-dataset modular loader, NLP router, and response generators
├── frontend/
│   ├── static/
│   │   ├── script.js               ← Asynchronous chat handler, theme persistence, copy & keyboard input
│   │   └── style.css               ← Dual-theme CSS variables, responsive message bubbles, and tables
│   └── templates/
│       └── index.html              ← Responsive chat interface with single-row scrollable suggestion chips
├── scripts/
│   ├── generate_karnataka.py       ← Dataset builder for Karnataka engineering colleges
│   └── generate_nits.py            ← Dataset builder for all 31 NITs + IIEST Shibpur
├── tests/
│   ├── test_chatbot.py             ← Core capability test suite (47 tests)
│   ├── test_fuzzy.py               ← Fuzzy matching & word-order tests (13 tests)
│   ├── test_mega_dataset.py        ← Nationwide IIT/NIT/KEA/regional tests (29 tests)
│   ├── test_paraphrases.py         ← Semantic paraphrase consistency suite (55 variations)
│   ├── test_suggestions.py         ← Contextual follow-up chip tests (10 tests)
│   ├── test_system.py              ← End-to-end Flask & frontend asset checks (21 tests)
│   └── verify_live_api.py          ← Live HTTP endpoint smoke test (16 queries)
├── .gitignore                      ← Ignores .venv, __pycache__, instance, .env, IDE, and OS files
├── README.md                       ← Complete project documentation
└── requirements.txt                ← Lightweight dependencies (Flask)
```

---

## 🚀 Installation & Setup

### 1. Prerequisites
- Python 3.8+ installed (tested on Python 3.12)
- Modern Web browser (Chrome, Edge, Firefox, Safari)

### 2. Install Dependencies
```bash
python -m venv .venv

# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Run the Verification Test Suites
Run all 6 automated offline test suites (175 checks total) from the project root:
```bash
# Test 1: Mega Dataset, IITs, NITs, KEA Codes, Quotas, Regional Filters (29 tests)
python tests/test_mega_dataset.py

# Test 2: Full Chatbot Core Capabilities (47 tests)
python tests/test_chatbot.py

# Test 3: Fuzzy Matching, Typos & Word-Order Independence (13 tests)
python tests/test_fuzzy.py

# Test 4: Semantic Paraphrase Consistency (55 variations)
python tests/test_paraphrases.py

# Test 5: Contextual Suggestion Chips (10 tests)
python tests/test_suggestions.py

# Test 6: Comprehensive System & Flask Route Checks (21 tests)
python tests/test_system.py
```

### 4. Start the Application
```bash
python backend/app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

While the Flask server is running, you can optionally run the live API smoke test (16 queries) in another terminal:
```bash
python tests/verify_live_api.py
```

### 5. Regenerating Datasets (Optional)
If you edit the dataset builder scripts, regenerate the JSON files under `backend/data/` with:
```bash
python scripts/generate_nits.py
python scripts/generate_karnataka.py
```

---

## 💬 Example Queries to Try

### Nationwide IIT & NIT Queries:
- `List all IITs`
- `List of NITs in India`
- `Tell me about IIT Madras`
- `What are the fees at IIT Bombay?`
- `What BTech courses does IIT Delhi offer?`
- `fees of nit warangal`
- `NIT Surathkal home state quota`
- `how does home state quota work in nits`

### Karnataka Regional & KEA Code Queries:
- `KCET code for RVCE`
- `KEA code for MITE`
- `what is the code of MSRIT`
- `kcet code of BMSCE`
- `Engineering colleges in Mangalore`
- `Colleges in Udupi`
- `Colleges in Dakshina Kannada`
- `Colleges in Bangalore under KCET`
- `Colleges in Mysuru`
- `Colleges in Hubli`

### Comparison Queries:
- `Compare NITK and RVCE`
- `Compare IIT Bombay and NIT Trichy`
- `Compare MITE and Sahyadri`
- `Compare IIT Madras and IIT Bombay`

### Typo Tolerance & Natural Language:
- `iit bomby fee`
- `nitk surathkl details`
- `colledges in mysur`
- `rvce fees structure btech`
- `btech fees in rvce`

---

## 🛡️ Data Verification and Ethics Policy

1. **Official Sources Only:** All data is cross-referenced with institution domains (`.ac.in`, `.edu.in`), official portals, or central statutory authorities (JoSAA, CSAB, KEA, COMEDK).
2. **Transparent References:** Every response displays verification timestamps and links to the official website so students can verify the most recent circulars.
3. **Zero Hallucination Guarantee:** Items without active confirmation from an authoritative source are explicitly recorded as `"Not verified"`.
