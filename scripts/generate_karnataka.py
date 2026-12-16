"""
generate_karnataka.py
Generates data/karnataka_engineering.json covering major Karnataka Engineering Institutions
across 4 distinct regions: Bengaluru, Coastal Karnataka, Mysuru & South, Central & North Karnataka.
"""
import json
import os

KARNATAKA_COLLEGES = [
    # ─────────────────────────────────────────────────────────────────────────────
    # 1. BENGALURU REGION
    # ─────────────────────────────────────────────────────────────────────────────
    {
        "id": "rvce",
        "name": "R.V. College of Engineering (RVCE), Bengaluru",
        "short_names": ["rvce", "rv college", "rv college of engineering", "rvce bangalore", "rvce bengaluru", "rv"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E005",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1963,
        "location": "Mysuru Road, RV Vidyaniketan Post, Bengaluru, Karnataka - 560059",
        "admission_channel": "KCET (KEA Counselling), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning (AIML)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Aerospace Engineering",
            "Biotechnology",
            "Chemical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year (KEA govt regulated)",
            "comedk_quota": "Approx. Rs. 2,81,000 per year (as per COMEDK consortium notification)",
            "management_quota": "Higher fee structure based on branch demand",
            "hostel_annual_approx": "Approx. Rs. 1,20,000 - Rs. 1,50,000 per year"
        },
        "hostel": "Separate on-campus residential hostels for boys and girls with multi-cuisine mess, gym, and Wi-Fi.",
        "placements": "Consistently ranked #1 among private/autonomous institutions in Karnataka with top-tier packages.",
        "official_website": "https://www.rvce.edu.in",
        "admissions_page": "https://www.rvce.edu.in/admission"
    },
    {
        "id": "bmsce",
        "name": "B.M.S. College of Engineering (BMSCE), Bengaluru",
        "short_names": ["bmsce", "bms college", "bms college of engineering", "bms", "bmsce bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E006",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1946,
        "location": "P.O. Box No. 1908, Bull Temple Road, Basavanagudi, Bengaluru, Karnataka - 560019",
        "admission_channel": "KCET (KEA Counselling), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Data Science",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Aerospace Engineering",
            "Medical Electronics"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year (Govt quota)",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,10,000 - Rs. 1,40,000 per year"
        },
        "hostel": "Historic Basavanagudi campus with modern high-rise hostel facilities, library, and sports center.",
        "placements": "Among the top preferred colleges in Karnataka with 300+ marquee companies visiting every year.",
        "official_website": "https://www.bmsce.ac.in",
        "admissions_page": "https://www.bmsce.ac.in/home/Admissions"
    },
    {
        "id": "msrit",
        "name": "Ramaiah Institute of Technology (MSRIT), Bengaluru",
        "short_names": ["msrit", "ramaiah", "ramaiah institute of technology", "ms ramaiah", "msrit bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E007",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1962,
        "location": "MSR Nagar, MSRIT Post, Mathikere, Bengaluru, Karnataka - 560054",
        "admission_channel": "KCET (KEA Counselling), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Industrial Engineering and Management",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,15,000 - Rs. 1,45,000 per year"
        },
        "hostel": "Safe and well-equipped hostels in Mathikere campus with multi-cuisine dining and high-speed internet.",
        "placements": "Outstanding recruitment records with massive hiring drives by top global product and services firms.",
        "official_website": "https://www.msrit.edu",
        "admissions_page": "https://www.msrit.edu/admissions.html"
    },
    {
        "id": "uvce",
        "name": "University Visvesvaraya College of Engineering (UVCE), Bengaluru",
        "short_names": ["uvce", "uvce bangalore", "university visvesvaraya college of engineering"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E001",
        "type": "State Autonomous Institute (IIT-model State Institution)",
        "established": 1917,
        "location": "KR Circle, Dr Ambedkar Veedhi, Bengaluru, Karnataka - 560001",
        "admission_channel": "KCET (Karnataka Examinations Authority) exclusively for 100% of seats",
        "entrance_exams": ["KCET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 40,000 - Rs. 55,000 per year (Subsidized Government Fee)",
            "hostel_annual_approx": "Approx. Rs. 30,000 - Rs. 45,000 per year (Govt Hostels at Jnana Bharathi)"
        },
        "hostel": "Heritage campus at KR Circle with hostel accommodation available at Jnana Bharathi campus.",
        "placements": "Extremely high ROI with nominal government fees and stellar placements across leading IT and core brands.",
        "official_website": "https://uvce.ac.in",
        "admissions_page": "https://uvce.ac.in/admission.php"
    },
    {
        "id": "pesu",
        "name": "PES University (PESU), Bengaluru",
        "short_names": ["pesu", "pes university", "pesit", "pes bangalore", "pes"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E013",
        "type": "State Private University",
        "established": 1988,
        "location": "100 Feet Ring Road, BSK III Stage, Bengaluru, Karnataka - 560085",
        "admission_channel": "KCET (KEA Counselling), PESSAT (University Entrance Exam), JEE Main",
        "entrance_exams": ["KCET", "PESSAT", "JEE Main"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning (AIML)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year (via KEA)",
            "pessat_quota": "Approx. Rs. 4,50,000 - Rs. 5,00,000 per year (for CSE)",
            "hostel_annual_approx": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year"
        },
        "hostel": "World-class campus facilities with modern high-rise hostels, athletic fields, and food courts.",
        "placements": "Tier-1 placement hub known for top compensation packages and huge recruiter interest.",
        "official_website": "https://www.pes.edu",
        "admissions_page": "https://www.pes.edu/admissions"
    },
    {
        "id": "dsce",
        "name": "Dayananda Sagar College of Engineering (DSCE), Bengaluru",
        "short_names": ["dsce", "dayananda sagar", "dayananda sagar college of engineering", "dsce bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E010",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1979,
        "location": "Shavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru, Karnataka - 560078",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Cyber Security",
            "Electronics and Communication Engineering (ECE)",
            "Aeronautical Engineering",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,20,000 - Rs. 1,50,000 per year"
        },
        "hostel": "Vibrant 29-acre campus with residential blocks, amphitheatre, hospital, and food courts.",
        "placements": "Extensive placement drives with over 200 companies visiting annually.",
        "official_website": "https://www.dsce.edu.in",
        "admissions_page": "https://www.dsce.edu.in/admissions"
    },
    {
        "id": "bit_bangalore",
        "name": "Bangalore Institute of Technology (BIT), Bengaluru",
        "short_names": ["bit", "bit bangalore", "bangalore institute of technology", "bit bengaluru"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E008",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1979,
        "location": "KR Road, V V Puram, Bengaluru, Karnataka - 560004",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,00,000 - Rs. 1,30,000 per year"
        },
        "hostel": "Located in the heart of Bengaluru at VV Puram with separate accommodations for students.",
        "placements": "Very active placement cell with consistent hiring by top Indian and global IT brands.",
        "official_website": "https://bit-bangalore.edu.in",
        "admissions_page": "https://bit-bangalore.edu.in/admissions"
    },
    {
        "id": "smvit",
        "name": "Sir M. Visvesvaraya Institute of Technology (Sir MVIT), Bengaluru",
        "short_names": ["smvit", "sir mvit", "mvit", "sir m visvesvaraya institute of technology", "smvit bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E012",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1986,
        "location": "Krishnadevaraya Nagar, Hunasamaranahalli, International Airport Road, Bengaluru - 562157",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 95,000 - Rs. 1,25,000 per year"
        },
        "hostel": "Expansive 133-acre campus near Kempegowda International Airport with hostel facilities and sports amenities.",
        "placements": "Steady placements across software development, automotive, and infrastructure sectors.",
        "official_website": "https://www.sirmvit.edu",
        "admissions_page": "https://www.sirmvit.edu/admissions"
    },
    {
        "id": "bmsit",
        "name": "BMS Institute of Technology and Management (BMSIT&M), Bengaluru",
        "short_names": ["bmsit", "bmsit&m", "bms institute of technology", "bmsit yelahanka"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E092",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2002,
        "location": "Doddaballapur Main Road, Avalahalli, Yelahanka, Bengaluru, Karnataka - 560064",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,10,000 - Rs. 1,40,000 per year"
        },
        "hostel": "Peaceful Yelahanka campus with on-campus student residences and recreation facilities.",
        "placements": "High placement synergy with BMS Educational Trust sharing premier recruitment drives.",
        "official_website": "https://bmsit.ac.in",
        "admissions_page": "https://bmsit.ac.in/admission"
    },
    {
        "id": "rnsit",
        "name": "RNS Institute of Technology (RNSIT), Bengaluru",
        "short_names": ["rnsit", "rns", "rns institute of technology", "rnsit bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E094",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2001,
        "location": "Dr. Vishnuvardhan Road, Post Channasandra, RR Nagar, Bengaluru, Karnataka - 560098",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,00,000 - Rs. 1,30,000 per year"
        },
        "hostel": "Well-planned campus in RR Nagar with student hostels, sports grounds, and Wi-Fi.",
        "placements": "Very strong placement statistics in software testing, core development, and product firms.",
        "official_website": "https://www.rnsit.ac.in",
        "admissions_page": "https://www.rnsit.ac.in/admissions"
    },
    {
        "id": "cmrit",
        "name": "CMR Institute of Technology (CMRIT), Bengaluru",
        "short_names": ["cmrit", "cmr institute of technology", "cmrit whitefield", "cmrit bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E097",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2000,
        "location": "132 AECS Layout, ITPL Main Road, Kundalahalli, Bengaluru, Karnataka - 560037",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Data Science",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,15,000 - Rs. 1,40,000 per year"
        },
        "hostel": "Located in Whitefield IT corridor with proximity to tech parks and comfortable hostels.",
        "placements": "High placement conversion thanks to immediate access to major IT parks and tech hubs.",
        "official_website": "https://www.cmrit.ac.in",
        "admissions_page": "https://www.cmrit.ac.in/admissions"
    },
    {
        "id": "nhce",
        "name": "New Horizon College of Engineering (NHCE), Bengaluru",
        "short_names": ["nhce", "new horizon", "new horizon college of engineering", "nhce bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E109",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2001,
        "location": "Bellandur Main Road, Near Marathahalli, Bengaluru, Karnataka - 560103",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,20,000 - Rs. 1,60,000 per year"
        },
        "hostel": "Centrally located on the Outer Ring Road with modern hostel amenities and cafeteria.",
        "placements": "100% placement assistance with top MNCs participating in annual recruitment drives.",
        "official_website": "https://newhorizonindia.edu/nhengineering",
        "admissions_page": "https://newhorizonindia.edu/nhengineering/admissions"
    },
    {
        "id": "oxford_engineering",
        "name": "The Oxford College of Engineering, Bengaluru",
        "short_names": ["oxford engineering", "the oxford college of engineering", "oxford college bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E099",
        "type": "Affiliated to VTU",
        "established": 2000,
        "location": "Hosur Road, Bommanahalli, Bengaluru, Karnataka - 560068",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Biotechnology",
            "Civil Engineering",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,25,000 per year",
            "hostel_annual_approx": "Approx. Rs. 90,000 - Rs. 1,20,000 per year"
        },
        "hostel": "Hostel facilities located in Bommanahalli along Hosur Road with dining amenities.",
        "placements": "Good placement drives across IT and healthcare engineering sectors.",
        "official_website": "http://www.theoxford.edu/engineering",
        "admissions_page": "http://www.theoxford.edu/engineering/admissions.htm"
    },
    {
        "id": "mvjce",
        "name": "MVJ College of Engineering (MVJCE), Bengaluru",
        "short_names": ["mvjce", "mvj", "mvj college of engineering", "mvj bangalore"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E016",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1982,
        "location": "Near ITPB, Channasandra, Kadugodi Post, Whitefield, Bengaluru - 560067",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Aeronautical Engineering",
            "Aerospace Engineering",
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,60,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,00,000 - Rs. 1,35,000 per year"
        },
        "hostel": "15-acre green campus in Whitefield with hostels, aeronautical flight labs, and sports.",
        "placements": "Pioneer in aeronautical and aerospace engineering education with strong aviation placements.",
        "official_website": "https://www.mvjce.edu.in",
        "admissions_page": "https://www.mvjce.edu.in/admissions"
    },
    {
        "id": "nmit",
        "name": "Nitte Meenakshi Institute of Technology (NMIT), Bengaluru",
        "short_names": ["nmit", "nmit bangalore", "nitte meenakshi", "nmit yelahanka"],
        "category": "Karnataka_Engineering",
        "region": "Bengaluru Region",
        "district": "Bengaluru Urban",
        "city": "Bengaluru",
        "state": "Karnataka",
        "kea_code": "E108",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2001,
        "location": "Govindapura, Gollahalli, P.B.No.6429, Yelahanka, Bengaluru, Karnataka - 560064",
        "admission_channel": "KCET, COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Aeronautical Engineering",
            "Artificial Intelligence and Machine Learning",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 1,10,000 - Rs. 1,45,000 per year"
        },
        "hostel": "23-acre campus in North Bengaluru with satellite communication lab and on-campus hostels.",
        "placements": "Renowned for aerospace, small satellite research, and high placement offers.",
        "official_website": "https://www.nmit.ac.in",
        "admissions_page": "https://www.nmit.ac.in/admission.php"
    },

    # ─────────────────────────────────────────────────────────────────────────────
    # 2. COASTAL KARNATAKA / DAKSHINA KANNADA & UDUPI
    # ─────────────────────────────────────────────────────────────────────────────
    {
        "id": "mite",
        "name": "Mangalore Institute of Technology and Engineering (MITE), Moodabidri",
        "short_names": ["mite", "mite moodabidri", "mite moodbidri", "mite mangalore", "mangalore institute of technology and engineering"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Moodabidri",
        "state": "Karnataka",
        "kea_code": "E142",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2007,
        "location": "Badaga Mijar, Near Moodabidri, Mangaluru, Dakshina Kannada, Karnataka - 574225",
        "admission_channel": "KCET (KEA Code E142), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning (AIML)",
            "Information Science and Engineering (ISE)",
            "Computer Science & Engineering (IoT)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Mechatronics Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year (Govt quota via KEA)",
            "comedk_quota": "Approx. Rs. 1,80,000 - Rs. 2,25,000 per year",
            "hostel_annual_approx": "Approx. Rs. 75,000 - Rs. 95,000 per year (including mess)"
        },
        "hostel": "Lush 70-acre green campus with AC/Non-AC student hostels, Wi-Fi, cafeteria, and indoor sports arena.",
        "placements": "Excellent placement records in Mangaluru region with tie-ups with Bosch, Toyota, Siemens, and IT MNCs.",
        "official_website": "https://mite.ac.in",
        "admissions_page": "https://mite.ac.in/admissions"
    },
    {
        "id": "nmamit_nitte",
        "name": "NMAM Institute of Technology (NMAMIT), Nitte",
        "short_names": ["nmamit", "nmamit nitte", "nitte nmamit", "nitte engineering college", "nmamit karkala"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Udupi",
        "city": "Nitte",
        "state": "Karnataka",
        "kea_code": "E017",
        "type": "Constituent College of Nitte (Deemed to be University)",
        "established": 1986,
        "location": "Nitte, Karkala Taluk, Udupi District, Karnataka - 574110",
        "admission_channel": "NUCAT (Nitte University Common Admission Test), KCET (KEA Code E017)",
        "entrance_exams": ["NUCAT", "KCET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning (AIML)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Biotechnology",
            "Robotics and Artificial Intelligence"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year (KEA)",
            "nucat_deemed_quota": "Approx. Rs. 2,50,000 - Rs. 3,50,000 per year depending on branch",
            "hostel_annual_approx": "Approx. Rs. 85,000 - Rs. 1,20,000 per year"
        },
        "hostel": "Beautiful 125-acre valley campus with on-campus residences, gym, athletic grounds, and healthcare.",
        "placements": "Among the top institutions in Coastal Karnataka with top Japanese and multinational company hirings.",
        "official_website": "https://nmamit.nitte.edu.in",
        "admissions_page": "https://nitte.edu.in/admission"
    },
    {
        "id": "sahyadri",
        "name": "Sahyadri College of Engineering & Management, Mangaluru",
        "short_names": ["sahyadri", "sahyadri college", "sahyadri mangalore", "sahyadri mangaluru"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Mangaluru",
        "state": "Karnataka",
        "kea_code": "E143",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2007,
        "location": "Sahyadri Campus, Adyar, Mangaluru, Dakshina Kannada, Karnataka - 575007",
        "admission_channel": "KCET (KEA Code E143), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Data Science",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Robotics and Automation"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,00,000 - Rs. 2,40,000 per year",
            "hostel_annual_approx": "Approx. Rs. 80,000 - Rs. 1,10,000 per year"
        },
        "hostel": "Picturesque riverside campus on Netravathi river with cutting-edge incubation and robotics centers.",
        "placements": "Outstanding placement cell with highest CTC crossing 40+ LPA in international software giants.",
        "official_website": "https://sahyadri.edu.in",
        "admissions_page": "https://sahyadri.edu.in/admissions"
    },
    {
        "id": "sjec_mangalore",
        "name": "St Joseph Engineering College (SJEC), Vamanjoor, Mangaluru",
        "short_names": ["sjec", "sjec vamanjoor", "st joseph engineering college", "sjec mangalore"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Mangaluru",
        "state": "Karnataka",
        "kea_code": "E114",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 2002,
        "location": "Vamanjoor, Mangaluru, Dakshina Kannada, Karnataka - 575028",
        "admission_channel": "KCET (KEA Code E114), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,00,000 - Rs. 2,25,000 per year",
            "hostel_annual_approx": "Approx. Rs. 75,000 - Rs. 1,00,000 per year"
        },
        "hostel": "Peaceful green campus in Vamanjoor with separate hostels, chapel, sports facilities, and mess.",
        "placements": "High placement track record with major IT service, product, and manufacturing companies.",
        "official_website": "https://sjec.ac.in",
        "admissions_page": "https://sjec.ac.in/admission"
    },
    {
        "id": "canara_engineering",
        "name": "Canara Engineering College (CEC), Benjanapadavu, Mangaluru",
        "short_names": ["canara engineering", "canara college", "canara engineering college", "cec mangalore"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Mangaluru",
        "state": "Karnataka",
        "kea_code": "E111",
        "type": "Affiliated to VTU",
        "established": 2001,
        "location": "Benjanapadavu, Bantwal Taluk, Mangaluru, Dakshina Kannada, Karnataka - 574219",
        "admission_channel": "KCET (KEA Code E111), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Computer Science & Business Systems (CSBS)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,60,000 - Rs. 2,00,000 per year",
            "hostel_annual_approx": "Approx. Rs. 70,000 - Rs. 90,000 per year"
        },
        "hostel": "Calm coastal countryside campus in Benjanapadavu with safe and clean hostel accommodations.",
        "placements": "Consistently high placement rate backed by the reputed Canara High School Association.",
        "official_website": "https://canaraengineering.in",
        "admissions_page": "https://canaraengineering.in/admissions"
    },
    {
        "id": "aiet_moodabidri",
        "name": "Alva's Institute of Engineering & Technology (AIET), Moodabidri",
        "short_names": ["aiet", "alvas", "alvas engineering college", "aiet moodabidri", "alvas moodabidri"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Moodabidri",
        "state": "Karnataka",
        "kea_code": "E138",
        "type": "Affiliated to VTU",
        "established": 2008,
        "location": "Shobhavana Campus, Mijar, Moodabidri, Dakshina Kannada, Karnataka - 574225",
        "admission_channel": "KCET (KEA Code E138), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,60,000 - Rs. 2,00,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 85,000 per year"
        },
        "hostel": "Scenic Shobhavana herbal campus in Mijar with spacious student hostels and sports centers.",
        "placements": "Host of Alva's Pragati mega placement drive connecting thousands of students with 200+ companies.",
        "official_website": "https://aiet.org.in",
        "admissions_page": "https://aiet.org.in/admissions"
    },
    {
        "id": "yenepoya_engineering",
        "name": "Yenepoya Institute of Technology (YIT), Moodabidri",
        "short_names": ["yenepoya engineering", "yit moodabidri", "yenepoya institute of technology", "yit"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Moodabidri",
        "state": "Karnataka",
        "kea_code": "E148",
        "type": "Affiliated to VTU",
        "established": 2008,
        "location": "N.H. 13, Thodar, Moodabidri, Dakshina Kannada, Karnataka - 574225",
        "admission_channel": "KCET (KEA Code E148), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 85,000 per year"
        },
        "hostel": "Campus in Thodar near Moodabidri with hostel buildings, cafeteria, and bus transport.",
        "placements": "Active placement assistance in software services, manufacturing, and IT infrastructure.",
        "official_website": "https://yit.edu.in",
        "admissions_page": "https://yit.edu.in/admission"
    },
    {
        "id": "bearys_institute",
        "name": "Bearys Institute of Technology (BIT Mangalore), Boliyar",
        "short_names": ["bearys", "bearys institute of technology", "bit boliyar", "bearys mangalore"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Mangaluru",
        "state": "Karnataka",
        "kea_code": "E158",
        "type": "Affiliated to VTU",
        "established": 2009,
        "location": "Boliyar, Near Mangalore University, Mangaluru, Dakshina Kannada, Karnataka - 574153",
        "admission_channel": "KCET (KEA Code E158), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Civil Engineering",
            "Mechanical Engineering",
            "Electronics and Communication Engineering (ECE)"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,40,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 85,000 per year"
        },
        "hostel": "India's first green architecture engineering college campus with eco-friendly hostels.",
        "placements": "Placement cell supporting career pathways in design, coding, and environmental engineering.",
        "official_website": "https://bitmangalore.edu.in",
        "admissions_page": "https://bitmangalore.edu.in/admissions"
    },
    {
        "id": "vcet_puttur",
        "name": "Vivekananda College of Engineering & Technology (VCET), Puttur",
        "short_names": ["vcet", "vcet puttur", "vivekananda college puttur"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Dakshina Kannada",
        "city": "Puttur",
        "state": "Karnataka",
        "kea_code": "E112",
        "type": "Affiliated to VTU",
        "established": 2001,
        "location": "Nehru Nagar, Puttur, Dakshina Kannada, Karnataka - 574203",
        "admission_channel": "KCET (KEA Code E112), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,90,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 85,000 per year"
        },
        "hostel": "Campus in Puttur town with student hostels, cultural activities, and athletic grounds.",
        "placements": "Regular placement drives across software development, core manufacturing, and banking.",
        "official_website": "https://vcetputtur.ac.in",
        "admissions_page": "https://vcetputtur.ac.in/admissions"
    },
    {
        "id": "smvitm_bantakal",
        "name": "Shri Madhwa Vadiraja Institute of Technology & Management (SMVITM), Bantakal, Udupi",
        "short_names": ["smvitm", "smvitm bantakal", "bantakal college", "madhwa vadiraja institute"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Udupi",
        "city": "Udupi",
        "state": "Karnataka",
        "kea_code": "E174",
        "type": "Affiliated to VTU",
        "established": 2010,
        "location": "Vishwothama Nagar, Bantakal, Udupi, Karnataka - 574115",
        "admission_channel": "KCET (KEA Code E174), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Civil Engineering",
            "Mechanical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 60,000 - Rs. 80,000 per year"
        },
        "hostel": "Rural serene campus in Bantakal with hygienic vegetarian dining and dedicated hostels.",
        "placements": "Good career guidance cell with recruitment in leading IT services and local industry.",
        "official_website": "https://sode-edu.in",
        "admissions_page": "https://sode-edu.in/admissions"
    },
    {
        "id": "mit_manipal",
        "name": "Manipal Institute of Technology (MIT), Manipal",
        "short_names": ["mit manipal", "manipal institute of technology", "manipal engineering", "mahe manipal"],
        "category": "Karnataka_Engineering",
        "region": "Coastal Karnataka",
        "district": "Udupi",
        "city": "Manipal",
        "state": "Karnataka",
        "kea_code": "MAHE (Direct MET Exam)",
        "type": "Deemed to be University (MAHE)",
        "established": 1957,
        "location": "Udupi - Karkala Road, Eshwar Nagar, Manipal, Udupi, Karnataka - 576104",
        "admission_channel": "MET (Manipal Entrance Test) conducted by MAHE",
        "entrance_exams": ["MET (Manipal Entrance Test)"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Data Science and Engineering",
            "Aeronautical Engineering",
            "Automobile Engineering",
            "Electronics and Communication Engineering (ECE)",
            "Biomedical Engineering",
            "Mechanical Engineering",
            "Chemical Engineering"
        ],
        "approx_fee": {
            "tuition_annual_approx": "Approx. Rs. 4,50,000 - Rs. 5,10,000 per year (depending on branch)",
            "hostel_annual_approx": "Approx. Rs. 1,30,000 - Rs. 1,90,000 per year (AC/Non-AC options)"
        },
        "hostel": "Flagship university town with world-class residential halls, sports arena (MARENA), and multi-cuisine messes.",
        "placements": "One of India's premier private tech institutes with top international and Indian packages.",
        "official_website": "https://manipal.edu/mit.html",
        "admissions_page": "https://manipal.edu/mit/admissions.html"
    },

    # ─────────────────────────────────────────────────────────────────────────────
    # 3. MYSURU & SOUTH KARNATAKA
    # ─────────────────────────────────────────────────────────────────────────────
    {
        "id": "sjce_mysuru",
        "name": "Sri Jayachamarajendra College of Engineering (SJCE / JSS STU), Mysuru",
        "short_names": ["sjce", "sjce mysuru", "sjce mysore", "jss stu", "jss science and technology university"],
        "category": "Karnataka_Engineering",
        "region": "Mysuru & South Karnataka",
        "district": "Mysuru",
        "city": "Mysuru",
        "state": "Karnataka",
        "kea_code": "E003",
        "type": "Constituent College of JSS Science & Technology University",
        "established": 1963,
        "location": "JSS Technical Institutions Campus, Manasagangothri, Mysuru, Karnataka - 570006",
        "admission_channel": "KCET (KEA Code E003), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Polymer Science and Technology",
            "Environmental Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 85,000 - Rs. 1,15,000 per year"
        },
        "hostel": "Huge 102-acre lush green campus in Mysuru with on-campus residences and sports grounds.",
        "placements": "Top destination in South Karnataka with high recruitment in IT, core manufacturing, and automotive.",
        "official_website": "https://jssstuniv.in",
        "admissions_page": "https://jssstuniv.in/admissions"
    },
    {
        "id": "nie_mysuru",
        "name": "The National Institute of Engineering (NIE), Mysuru",
        "short_names": ["nie", "nie mysuru", "nie mysore", "national institute of engineering mysore"],
        "category": "Karnataka_Engineering",
        "region": "Mysuru & South Karnataka",
        "district": "Mysuru",
        "city": "Mysuru",
        "state": "Karnataka",
        "kea_code": "E004",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1946,
        "location": "Manandavadi Road, Mysuru, Karnataka - 570008 (South Campus & North Campus)",
        "admission_channel": "KCET (KEA Code E004), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Industrial and Production Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,81,000 per year",
            "hostel_annual_approx": "Approx. Rs. 85,000 - Rs. 1,20,000 per year"
        },
        "hostel": "Premier heritage institution (second oldest in Karnataka) with separate South and North campus hostels.",
        "placements": "Pioneering alumni network (including Narayana Murthy) and high-package placements every year.",
        "official_website": "https://nie.ac.in",
        "admissions_page": "https://nie.ac.in/admission"
    },
    {
        "id": "vvce_mysuru",
        "name": "Vidyavardhaka College of Engineering (VVCE), Mysuru",
        "short_names": ["vvce", "vvce mysuru", "vvce mysore", "vidyavardhaka"],
        "category": "Karnataka_Engineering",
        "region": "Mysuru & South Karnataka",
        "district": "Mysuru",
        "city": "Mysuru",
        "state": "Karnataka",
        "kea_code": "E081",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1997,
        "location": "P.B. No. 206, Kannada Sahitya Parishat Road, III Stage, Gokulam, Mysuru - 570002",
        "admission_channel": "KCET (KEA Code E081), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,00,000 - Rs. 2,40,000 per year",
            "hostel_annual_approx": "Approx. Rs. 75,000 - Rs. 1,00,000 per year"
        },
        "hostel": "Located in tranquil Gokulam area of Mysuru with well-managed student accommodations.",
        "placements": "Consistent recruitment drives by leading tech companies, fintech firms, and core builders.",
        "official_website": "https://vvce.ac.in",
        "admissions_page": "https://vvce.ac.in/admissions"
    },
    {
        "id": "pesce_mandya",
        "name": "P.E.S. College of Engineering (PESCE), Mandya",
        "short_names": ["pesce", "pesce mandya", "pes mandya", "pes college of engineering mandya"],
        "category": "Karnataka_Engineering",
        "region": "Mysuru & South Karnataka",
        "district": "Mandya",
        "city": "Mandya",
        "state": "Karnataka",
        "kea_code": "E002",
        "type": "Autonomous (Govt. Aided, Affiliated to VTU)",
        "established": 1962,
        "location": "PES Engineering College Road, Mandya, Karnataka - 571401",
        "admission_channel": "KCET (KEA Code E002), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Automobile Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 55,000 - Rs. 1,07,000 per year (Aided / Un-aided quota)",
            "comedk_quota": "Approx. Rs. 1,80,000 - Rs. 2,20,000 per year",
            "hostel_annual_approx": "Approx. Rs. 60,000 - Rs. 85,000 per year"
        },
        "hostel": "62-acre campus in sugar city Mandya with low-cost aided student hostels and mess.",
        "placements": "Historic reputation with high placement rates across software, automotive, and power sectors.",
        "official_website": "https://pescemandya.org",
        "admissions_page": "https://pescemandya.org/admission"
    },
    {
        "id": "mce_hassan",
        "name": "Malnad College of Engineering (MCE), Hassan",
        "short_names": ["mce", "mce hassan", "malnad college of engineering", "malnad"],
        "category": "Karnataka_Engineering",
        "region": "Mysuru & South Karnataka",
        "district": "Hassan",
        "city": "Hassan",
        "state": "Karnataka",
        "kea_code": "E014",
        "type": "Autonomous (Govt. Aided, Affiliated to VTU)",
        "established": 1960,
        "location": "Post Box No. 54, Salagame Road, Hassan, Karnataka - 573202",
        "admission_channel": "KCET (KEA Code E014), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 55,000 - Rs. 1,07,000 per year",
            "comedk_quota": "Approx. Rs. 1,80,000 - Rs. 2,20,000 per year",
            "hostel_annual_approx": "Approx. Rs. 60,000 - Rs. 80,000 per year"
        },
        "hostel": "44-acre green campus in Malnad region with residential blocks, sports pavilion, and library.",
        "placements": "Distinguished government-aided college with established placement partnerships.",
        "official_website": "https://www.mcehassan.ac.in",
        "admissions_page": "https://www.mcehassan.ac.in/admission"
    },

    # ─────────────────────────────────────────────────────────────────────────────
    # 4. CENTRAL & NORTH KARNATAKA
    # ─────────────────────────────────────────────────────────────────────────────
    {
        "id": "kle_tech_hubballi",
        "name": "KLE Technological University (KLE Tech / BVBCET), Hubballi",
        "short_names": ["kle tech", "bvbcet", "kle hubli", "kle technological university", "bvb hubli", "kle tech hubballi"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Dharwad",
        "city": "Hubballi",
        "state": "Karnataka",
        "kea_code": "E015",
        "type": "State Private University (Formerly B.V. Bhoomaraddi College)",
        "established": 1947,
        "location": "B.V. Bhoomaraddi Campus, Vidyanagar, Hubballi, Karnataka - 580031",
        "admission_channel": "KCET (KEA Code E015), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Robotics and Automation",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,40,000 - Rs. 2,60,000 per year",
            "hostel_annual_approx": "Approx. Rs. 75,000 - Rs. 1,05,000 per year"
        },
        "hostel": "64-acre heritage campus in Vidyanagar with modern hostel blocks, incubation park, and sports complexes.",
        "placements": "Pinnacle engineering institute of North Karnataka with high recruitment in auto and software tech.",
        "official_website": "https://www.kletech.ac.in",
        "admissions_page": "https://www.kletech.ac.in/admissions"
    },
    {
        "id": "sdmcet_dharwad",
        "name": "SDM College of Engineering & Technology (SDMCET), Dharwad",
        "short_names": ["sdmcet", "sdm dharwad", "sdm college of engineering", "sdm engineering dharwad"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Dharwad",
        "city": "Dharwad",
        "state": "Karnataka",
        "kea_code": "E025",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1979,
        "location": "Kalghatgi Road, Dhavalagiri, Dharwad, Karnataka - 580002",
        "admission_channel": "KCET (KEA Code E025), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,80,000 - Rs. 2,20,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 90,000 per year"
        },
        "hostel": "Serene 72-acre hilltop campus in Dharwad with separate hostel complexes and vegetarian dining.",
        "placements": "High placement track record with top multinational IT service and core companies.",
        "official_website": "https://sdmcet.ac.in",
        "admissions_page": "https://sdmcet.ac.in/admissions"
    },
    {
        "id": "kls_git_belagavi",
        "name": "KLS Gogte Institute of Technology (GIT), Belagavi",
        "short_names": ["git belagavi", "kls git", "gogte institute of technology", "git belgaum"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Belagavi",
        "city": "Belagavi",
        "state": "Karnataka",
        "kea_code": "E022",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1979,
        "location": "Jnana Ganga, Khanapur Road, Udyambag, Belagavi, Karnataka - 590008",
        "admission_channel": "KCET (KEA Code E022), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Aeronautical Engineering",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,80,000 - Rs. 2,20,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 90,000 per year"
        },
        "hostel": "23-acre campus in Udyambag with on-campus boys and girls hostels and Wi-Fi.",
        "placements": "Strong placements in automotive, aerospace, precision manufacturing, and software.",
        "official_website": "https://git.edu",
        "admissions_page": "https://git.edu/admissions"
    },
    {
        "id": "bec_bagalkot",
        "name": "Basaveshwar Engineering College (BEC), Bagalkot",
        "short_names": ["bec", "bec bagalkot", "basaveshwar engineering college"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Bagalkot",
        "city": "Bagalkot",
        "state": "Karnataka",
        "kea_code": "E021",
        "type": "Autonomous (Govt. Aided, Affiliated to VTU)",
        "established": 1963,
        "location": "Vidyagiri, Bagalkot, Karnataka - 587102",
        "admission_channel": "KCET (KEA Code E021), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 55,000 - Rs. 1,07,000 per year",
            "comedk_quota": "Approx. Rs. 1,60,000 - Rs. 2,00,000 per year",
            "hostel_annual_approx": "Approx. Rs. 55,000 - Rs. 75,000 per year"
        },
        "hostel": "Huge 68-acre campus in Vidyagiri with affordable hostel amenities and dining.",
        "placements": "Well-regarded government-aided institution with stable campus recruitment.",
        "official_website": "https://www.becbgk.edu",
        "admissions_page": "https://www.becbgk.edu/admissions"
    },
    {
        "id": "sit_tumakuru",
        "name": "Siddaganga Institute of Technology (SIT), Tumakuru",
        "short_names": ["sit", "sit tumakuru", "sit tumkur", "siddaganga institute of technology"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Tumakuru",
        "city": "Tumakuru",
        "state": "Karnataka",
        "kea_code": "E011",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1963,
        "location": "B.H. Road, Tumakuru, Karnataka - 572103",
        "admission_channel": "KCET (KEA Code E011), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Artificial Intelligence and Data Science",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 2,40,000 - Rs. 2,60,000 per year",
            "hostel_annual_approx": "Approx. Rs. 65,000 - Rs. 90,000 per year"
        },
        "hostel": "65-acre campus under Sree Siddaganga Math with disciplined, clean hostels and vegetarian mess.",
        "placements": "Among the top institutions in Karnataka with high placement rates in IT and core sectors.",
        "official_website": "http://www.sit.ac.in",
        "admissions_page": "http://www.sit.ac.in/html/admission.html"
    },
    {
        "id": "pda_kalaburagi",
        "name": "Poojya Doddappa Appa College of Engineering (PDA), Kalaburagi",
        "short_names": ["pda", "pda kalaburagi", "pda gulbarga", "pda college of engineering"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Kalaburagi",
        "city": "Kalaburagi",
        "state": "Karnataka",
        "kea_code": "E020",
        "type": "Autonomous (Govt. Aided, Affiliated to VTU)",
        "established": 1958,
        "location": "Aiwan-E-Shahi Area, Kalaburagi, Karnataka - 585102",
        "admission_channel": "KCET (KEA Code E020), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Ceramic and Cement Technology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 55,000 - Rs. 1,07,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 50,000 - Rs. 70,000 per year"
        },
        "hostel": "Historic 70-acre campus in Kalyana-Karnataka region with on-campus student residences.",
        "placements": "Pioneering engineering college in Gulbarga region with good placement connections in cement and power industries.",
        "official_website": "https://www.pdaengg.com",
        "admissions_page": "https://www.pdaengg.com/admissions"
    },
    {
        "id": "ubdt_davanagere",
        "name": "University B.D.T. College of Engineering (UBDT), Davanagere",
        "short_names": ["ubdt", "ubdt davanagere", "ubdtce", "bdt college of engineering"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Davanagere",
        "city": "Davanagere",
        "state": "Karnataka",
        "kea_code": "E027",
        "type": "Constituent College of Davangere University (Government)",
        "established": 1951,
        "location": "Hadadi Road, Davanagere, Karnataka - 577004",
        "admission_channel": "KCET (KEA Code E027) exclusively for 100% of seats",
        "entrance_exams": ["KCET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Industrial and Production Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 40,000 - Rs. 50,000 per year (Subsidized Government Fee)",
            "hostel_annual_approx": "Approx. Rs. 35,000 - Rs. 50,000 per year"
        },
        "hostel": "One of Karnataka's oldest government engineering colleges with low-cost hostel facilities.",
        "placements": "Excellent ROI with nominal fee structure and good placement record in state government and private tech.",
        "official_website": "https://ubdtce.org",
        "admissions_page": "https://ubdtce.org/admission"
    },
    {
        "id": "biet_davanagere",
        "name": "Bapuji Institute of Engineering & Technology (BIET), Davanagere",
        "short_names": ["biet", "biet davanagere", "bapuji institute of engineering and technology"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Davanagere",
        "city": "Davanagere",
        "state": "Karnataka",
        "kea_code": "E026",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1979,
        "location": "Post Box No. 325, Shamanur Road, Davanagere, Karnataka - 577004",
        "admission_channel": "KCET (KEA Code E026), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Textile Technology"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,60,000 - Rs. 2,00,000 per year",
            "hostel_annual_approx": "Approx. Rs. 60,000 - Rs. 85,000 per year"
        },
        "hostel": "63-acre campus with comprehensive facilities including textile mills exposure and hostels.",
        "placements": "Established industrial connections in textile, manufacturing, and IT consulting.",
        "official_website": "https://bietdvg.edu",
        "admissions_page": "https://bietdvg.edu/admissions"
    },
    {
        "id": "bldea_vijayapura",
        "name": "BLDEA's V.P. Dr. P.G. Halakatti College of Engineering, Vijayapura",
        "short_names": ["bldea", "bldea bijapur", "bldea vijayapura", "dr pg halakatti college of engineering"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Vijayapura",
        "city": "Vijayapura",
        "state": "Karnataka",
        "kea_code": "E024",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1980,
        "location": "Ashram Road, Vijayapura (Bijapur), Karnataka - 586103",
        "admission_channel": "KCET (KEA Code E024), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 55,000 - Rs. 75,000 per year"
        },
        "hostel": "Lush green campus with student hostels, cafeteria, and digital library in historical Vijayapura.",
        "placements": "Active placement training and campus hiring across national IT brands.",
        "official_website": "https://bldeacet.ac.in",
        "admissions_page": "https://bldeacet.ac.in/admission"
    },
    {
        "id": "rymec_ballari",
        "name": "Rao Bahadur Y. Mahabaleswarappa Engineering College (RYMEC), Ballari",
        "short_names": ["rymec", "rymec ballari", "rymec bellary", "bellary engineering college"],
        "category": "Karnataka_Engineering",
        "region": "Central & North Karnataka",
        "district": "Ballari",
        "city": "Ballari",
        "state": "Karnataka",
        "kea_code": "E023",
        "type": "Autonomous (Affiliated to VTU)",
        "established": 1980,
        "location": "Cantonment, Ballari, Karnataka - 583104",
        "admission_channel": "KCET (KEA Code E023), COMEDK UGET, Management Quota",
        "entrance_exams": ["KCET", "COMEDK UGET"],
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Science and Engineering (ISE)",
            "Electronics and Communication Engineering (ECE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Electrical and Electronics Engineering (EEE)"
        ],
        "approx_fee": {
            "kcet_govt_quota": "Approx. Rs. 1,07,000 - Rs. 1,12,000 per year",
            "comedk_quota": "Approx. Rs. 1,50,000 - Rs. 1,80,000 per year",
            "hostel_annual_approx": "Approx. Rs. 55,000 - Rs. 75,000 per year"
        },
        "hostel": "55-acre campus in Cantonment area with student hostels and sports ground.",
        "placements": "Strong recruiter connections with steel giants (JSW Steel) and IT service companies.",
        "official_website": "https://rymec.in",
        "admissions_page": "https://rymec.in/admissions"
    }
]

def main():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(project_root, "backend", "data")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "karnataka_engineering.json")

    data = {
        "_metadata": {
            "title": "Major Karnataka Engineering Colleges Categorized by 4 Regions",
            "description": "Comprehensive verified dataset for premier VTU Autonomous, Govt, and Private Engineering Institutions in Karnataka",
            "regions": [
                "Bengaluru Region",
                "Coastal Karnataka (Dakshina Kannada & Udupi)",
                "Mysuru & South Karnataka",
                "Central & North Karnataka"
            ],
            "admission_channels": [
                "KCET (Karnataka Common Entrance Test via KEA)",
                "COMEDK UGET (Consortium of Medical, Engineering and Dental Colleges of Karnataka)",
                "Institutional Entrance (MET, PESSAT)"
            ],
            "last_updated": "2024-10"
        },
        "colleges": KARNATAKA_COLLEGES
    }

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully generated {out_file} with {len(KARNATAKA_COLLEGES)} institutions.")

if __name__ == "__main__":
    main()
