"""
generate_nits.py
Script to generate data/nits.json containing all 31 NITs across India and IIEST Shibpur.
"""
import json
import os

NITS_DATA = [
    {
        "id": "nit_trichy",
        "name": "National Institute of Technology Tiruchirappalli (NIT Trichy)",
        "short_names": ["nit trichy", "nitt", "nit tiruchirappalli", "nit trichurappalli"],
        "category": "NIT",
        "established": 1964,
        "location": "Tanjore Main Road, National Highway 67, Tiruchirappalli, Tamil Nadu - 620015",
        "city": "Tiruchirappalli",
        "state": "Tamil Nadu",
        "region": "South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for candidates from Tamil Nadu / Puducherry, 50% Other State Quota via JEE Main.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Instrumentation and Control Engineering",
            "Metallurgical and Materials Engineering",
            "Production Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% tuition waiver for SC/ST/PwD and income < Rs. 1 Lakh/year. 2/3rd fee remission for income Rs. 1–5 Lakhs/year.",
            "hostel_per_semester": "Approx. Rs. 25,000 - Rs. 35,000 (including mess charges)"
        },
        "hostel": "Extensive residential campus with separate hostels for boys and girls, Wi-Fi, and mess facilities.",
        "placements": "Ranked #1 among NITs in India with top placement records across software, core engineering, and analytics.",
        "official_website": "https://www.nitt.edu",
        "admissions_page": "https://www.nitt.edu/home/admissions"
    },
    {
        "id": "nitk_surathkal",
        "name": "National Institute of Technology Karnataka (NITK), Surathkal",
        "short_names": ["nitk", "nitk surathkal", "nit surathkal", "nit karnataka", "surathkal nit"],
        "category": "NIT",
        "established": 1960,
        "location": "NH 66, Srinivasnagar, Surathkal, Mangaluru, Karnataka - 575025",
        "city": "Surathkal",
        "state": "Karnataka",
        "region": "Coastal Karnataka / South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB", "DASA (International)"],
        "home_state_quota": "50% Home State Quota reserved for candidates with Karnataka state code of eligibility; 50% All India / Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence",
            "Computational and Data Science (CDS)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering",
            "Mining Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% tuition waiver for SC/ST/PwD and families with annual income < Rs. 1 Lakh. 2/3rd remission for income between Rs. 1–5 Lakhs.",
            "hostel_per_semester": "Approx. Rs. 28,000 - Rs. 35,000 (managed by NITK Hostels Trust)"
        },
        "hostel": "Scenic coastal campus with its own private beach, 12+ boys hostels, 5+ girls hostels, mega mess, and high-speed LAN/Wi-Fi.",
        "placements": "Consistently among top 3 NITs in India for average CTC and placement percentage. Major tech and core giants visit every year.",
        "official_website": "https://www.nitk.ac.in",
        "admissions_page": "https://www.nitk.ac.in/admissions"
    },
    {
        "id": "nit_warangal",
        "name": "National Institute of Technology Warangal (NIT Warangal)",
        "short_names": ["nit warangal", "nitw", "nit w", "warangal nit"],
        "category": "NIT",
        "established": 1959,
        "location": "Hanamkonda, Warangal, Telangana - 506004",
        "city": "Warangal",
        "state": "Telangana",
        "region": "South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for candidates from Telangana & Andhra Pradesh (as per JoSAA guidelines), 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Central government NIT fee waiver scheme applies (100% waiver for SC/ST/PwD and income < Rs. 1 Lakh).",
            "hostel_per_semester": "Approx. Rs. 25,000 - Rs. 32,000"
        },
        "hostel": "First Regional Engineering College (REC) in India; extensive hostel amenities including Asia's largest single hostel block (Ultra Mega Hostel).",
        "placements": "Outstanding track record with strong alumni presence across global tech leaders, core PSUs, and MNCs.",
        "official_website": "https://www.nitw.ac.in",
        "admissions_page": "https://www.nitw.ac.in/admissions"
    },
    {
        "id": "nit_rourkela",
        "name": "National Institute of Technology Rourkela (NIT Rourkela)",
        "short_names": ["nit rourkela", "nitr", "nit rourkella", "rourkela nit"],
        "category": "NIT",
        "established": 1961,
        "location": "Sector 1, Rourkela, Sundargarh, Odisha - 769008",
        "city": "Rourkela",
        "state": "Odisha",
        "region": "East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Odisha candidates; 50% Other State Quota via JoSAA.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Ceramic Engineering",
            "Metallurgical and Materials Engineering",
            "Chemical Engineering",
            "Mining Engineering",
            "Biomedical Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Full and partial remissions as per standard NIT norms.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Sprawling 647-acre campus, fully residential with modern halls of residence for boys and girls.",
        "placements": "Consistently high placement rate across engineering disciplines, software developers, and research sectors.",
        "official_website": "https://www.nitrkl.ac.in",
        "admissions_page": "https://www.nitrkl.ac.in/Academics/AcademicAdmissions"
    },
    {
        "id": "vnit_nagpur",
        "name": "Visvesvaraya National Institute of Technology Nagpur (VNIT Nagpur)",
        "short_names": ["vnit nagpur", "vnit", "nit nagpur", "nagpur nit"],
        "category": "NIT",
        "established": 1960,
        "location": "South Ambazari Road, Ambazari, Nagpur, Maharashtra - 440010",
        "city": "Nagpur",
        "state": "Maharashtra",
        "region": "West India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Maharashtra state eligibility candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering",
            "Mining Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition fee remission policy based on category and parental income.",
            "hostel_per_semester": "Approx. Rs. 25,000 - Rs. 34,000"
        },
        "hostel": "215-acre green campus located in the heart of Nagpur city with separate hostel blocks and mess facilities.",
        "placements": "Very strong recruiter base from IT, automotive, energy, infrastructure, and financial services.",
        "official_website": "https://vnit.ac.in",
        "admissions_page": "https://vnit.ac.in/admission"
    },
    {
        "id": "mnit_jaipur",
        "name": "Malaviya National Institute of Technology Jaipur (MNIT Jaipur)",
        "short_names": ["mnit jaipur", "mnit", "nit jaipur", "jaipur nit"],
        "category": "NIT",
        "established": 1963,
        "location": "Jawahar Lal Nehru Marg, Jhalana Doongri, Jaipur, Rajasthan - 302017",
        "city": "Jaipur",
        "state": "Rajasthan",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Rajasthan candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 24,000 - Rs. 30,000"
        },
        "hostel": "Centrally located 317-acre campus in the Pink City with residential hostels, gymnasiums, and sports complexes.",
        "placements": "High placement statistics with reputed national and multinational corporations participating annually.",
        "official_website": "https://www.mnit.ac.in",
        "admissions_page": "https://www.mnit.ac.in/academics/admission.php"
    },
    {
        "id": "mnnit_allahabad",
        "name": "Motilal Nehru National Institute of Technology Allahabad (MNNIT Allahabad / Prayagraj)",
        "short_names": ["mnnit allahabad", "mnnit prayagraj", "mnnit", "nit allahabad", "nit prayagraj"],
        "category": "NIT",
        "established": 1961,
        "location": "Barrister Mullah Colony, Teliarganj, Prayagraj, Uttar Pradesh - 211004",
        "city": "Prayagraj",
        "state": "Uttar Pradesh",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Uttar Pradesh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Biotechnology",
            "Production and Industrial Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard central government fee waivers for reserved and economically weaker categories.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Fully residential institute along the banks of the Ganges with dedicated boys and girls hostels.",
        "placements": "Widely known for outstanding coding culture and high placement packages in software development and tech product firms.",
        "official_website": "http://www.mnnit.ac.in",
        "admissions_page": "http://www.mnnit.ac.in/index.php/admissions"
    },
    {
        "id": "nit_calicut",
        "name": "National Institute of Technology Calicut (NIT Calicut)",
        "short_names": ["nit calicut", "nitc", "nit kozhikode", "calicut nit"],
        "category": "NIT",
        "established": 1961,
        "location": "NIT Campus P.O., Chathamangalam, Kozhikode, Kerala - 673601",
        "city": "Kozhikode",
        "state": "Kerala",
        "region": "South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Kerala candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Biotechnology",
            "Production Engineering",
            "Engineering Physics"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and family income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 26,000 - Rs. 35,000"
        },
        "hostel": "Picturesque foothills campus spanning 120 hectares with modern residential hostels, Wi-Fi, and mess facilities.",
        "placements": "Among the top preferred NITs with high recruitment numbers in software development, core manufacturing, and consulting.",
        "official_website": "https://nitc.ac.in",
        "admissions_page": "https://nitc.ac.in/admissions"
    },
    {
        "id": "nit_silchar",
        "name": "National Institute of Technology Silchar (NIT Silchar)",
        "short_names": ["nit silchar", "nits", "silchar nit"],
        "category": "NIT",
        "established": 1967,
        "location": "Silchar - Hailakandi Road, Silchar, Cachar, Assam - 788010",
        "city": "Silchar",
        "state": "Assam",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Assam candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Electronics and Instrumentation Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard NIT tuition remissions apply.",
            "hostel_per_semester": "Approx. Rs. 20,000 - Rs. 28,000"
        },
        "hostel": "Expansive 625-acre natural lake campus with multiple residential halls, sports ground, and medical center.",
        "placements": "Remarkable growth in national coding contests and placement packages in top tech firms.",
        "official_website": "http://www.nits.ac.in",
        "admissions_page": "http://www.nits.ac.in/academic/admissions.php"
    },
    {
        "id": "nit_durgapur",
        "name": "National Institute of Technology Durgapur (NIT Durgapur)",
        "short_names": ["nit durgapur", "nitdgp", "durgapur nit"],
        "category": "NIT",
        "established": 1960,
        "location": "Mahatma Gandhi Avenue, A-Zone, Durgapur, Paschim Bardhaman, West Bengal - 713209",
        "city": "Durgapur",
        "state": "West Bengal",
        "region": "East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for West Bengal candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Central government NIT tuition waiver scheme applies.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "187-acre residential campus situated in the industrial hub of Durgapur with dedicated hostels for boys and girls.",
        "placements": "High placement percentage in steel, manufacturing, automobile, and IT sectors.",
        "official_website": "https://nitdgp.ac.in",
        "admissions_page": "https://nitdgp.ac.in/p/admission"
    },
    {
        "id": "nit_kurukshetra",
        "name": "National Institute of Technology Kurukshetra (NIT Kurukshetra)",
        "short_names": ["nit kurukshetra", "nitkkr", "kurukshetra nit"],
        "category": "NIT",
        "established": 1963,
        "location": "Thanesar, Kurukshetra, Haryana - 136119",
        "city": "Kurukshetra",
        "state": "Haryana",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Haryana candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Engineering (CE/CSE)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Industrial Engineering and Management"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "300-acre lush green campus with 9 boys hostels, 4 girls hostels, swimming pool, and sports arena.",
        "placements": "Prime destination for tech, consulting, and automotive firms due to proximity to the Delhi-NCR industrial corridor.",
        "official_website": "https://nitkkr.ac.in",
        "admissions_page": "https://nitkkr.ac.in/sub_courses.php"
    },
    {
        "id": "svnit_surat",
        "name": "Sardar Vallabhbhai National Institute of Technology Surat (SVNIT Surat)",
        "short_names": ["svnit surat", "svnit", "nit surat", "surat nit"],
        "category": "NIT",
        "established": 1961,
        "location": "Ichchhanath Circle, Dumas Road, Surat, Gujarat - 395007",
        "city": "Surat",
        "state": "Gujarat",
        "region": "West India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Gujarat candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Full/partial tuition waivers for low-income and reserved category students.",
            "hostel_per_semester": "Approx. Rs. 24,000 - Rs. 32,000"
        },
        "hostel": "250-acre scenic campus in diamond city Surat with Bhavan residences, open-air theatre, and sports grounds.",
        "placements": "Excellent placements across chemical, petrochemical, manufacturing, and IT engineering domains.",
        "official_website": "https://www.svnit.ac.in",
        "admissions_page": "https://www.svnit.ac.in/web/admission.php"
    },
    {
        "id": "manit_bhopal",
        "name": "Maulana Azad National Institute of Technology Bhopal (MANIT Bhopal)",
        "short_names": ["manit bhopal", "manit", "nit bhopal", "bhopal nit"],
        "category": "NIT",
        "established": 1960,
        "location": "Link Road Number 3, Near Kali Mata Mandir, Bhopal, Madhya Pradesh - 462003",
        "city": "Bhopal",
        "state": "Madhya Pradesh",
        "region": "Central India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Madhya Pradesh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Materials Science and Metallurgical Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 23,000 - Rs. 31,000"
        },
        "hostel": "Massive 650-acre green campus with 10 boys hostels, 2 girls hostels, central dispensary, and sports complex.",
        "placements": "Active placement cell with robust recruitment by heavy engineering, automotive, power, and software firms.",
        "official_website": "http://www.manit.ac.in",
        "admissions_page": "http://www.manit.ac.in/admission"
    },
    {
        "id": "nit_jalandhar",
        "name": "Dr. B. R. Ambedkar National Institute of Technology Jalandhar (NIT Jalandhar)",
        "short_names": ["nit jalandhar", "nitj", "dr b r ambedkar nit", "jalandhar nit"],
        "category": "NIT",
        "established": 1987,
        "location": "GT Road, Amritsar Bypass, Jalandhar, Punjab - 144008",
        "city": "Jalandhar",
        "state": "Punjab",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Punjab candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Textile Technology",
            "Instrumentation and Control Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD; 100% waiver for income < 1 LPA; 2/3rd for 1-5 LPA.",
            "hostel_per_semester": "Approx. Rs. 24,000 - Rs. 32,000"
        },
        "hostel": "154-acre modern campus along the Grand Trunk Road with furnished hostels, sports tracks, and dining halls.",
        "placements": "Consistent recruitment by IT companies, core engineering firms, and textile conglomerates.",
        "official_website": "https://www.nitj.ac.in",
        "admissions_page": "https://www.nitj.ac.in/index.php/nitj_cinfo/index/64"
    },
    {
        "id": "nit_jamshedpur",
        "name": "National Institute of Technology Jamshedpur (NIT Jamshedpur)",
        "short_names": ["nit jamshedpur", "nitjsr", "jamshedpur nit"],
        "category": "NIT",
        "established": 1960,
        "location": "Adityapur, Jamshedpur, Seraikela Kharsawan, Jharkhand - 831014",
        "city": "Jamshedpur",
        "state": "Jharkhand",
        "region": "East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Jharkhand candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Metallurgical and Materials Engineering",
            "Production and Industrial Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission norms apply.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Located near the Tata industrial corridor; fully residential campus with modern student hostels.",
        "placements": "Unmatched core placement advantage due to proximity to Tata Steel, Tata Motors, and heavy engineering industries.",
        "official_website": "https://www.nitjsr.ac.in",
        "admissions_page": "https://www.nitjsr.ac.in/Academic/Admissions"
    },
    {
        "id": "nit_patna",
        "name": "National Institute of Technology Patna (NIT Patna)",
        "short_names": ["nit patna", "nitp", "patna nit"],
        "category": "NIT",
        "established": 1886,
        "location": "Ashok Rajpath, Mahendru, Patna, Bihar - 800005 (New Bihta campus underway)",
        "city": "Patna",
        "state": "Bihar",
        "region": "East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Bihar candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < 1 LPA; 2/3rd for 1-5 LPA.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 28,000"
        },
        "hostel": "Historic campus overlooking the holy river Ganges with active hostels and upcoming 125-acre Bihta campus.",
        "placements": "Significant rise in placement figures across leading software developers and public sector units.",
        "official_website": "http://www.nitp.ac.in",
        "admissions_page": "http://www.nitp.ac.in/php/admission.php"
    },
    {
        "id": "nit_raipur",
        "name": "National Institute of Technology Raipur (NIT Raipur)",
        "short_names": ["nit raipur", "nitrr", "raipur nit"],
        "category": "NIT",
        "established": 1956,
        "location": "GE Road, Raipur, Chhattisgarh - 492010",
        "city": "Raipur",
        "state": "Chhattisgarh",
        "region": "Central India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Chhattisgarh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Mining Engineering",
            "Metallurgical and Materials Engineering",
            "Chemical Engineering",
            "Biomedical Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission norms apply.",
            "hostel_per_semester": "Approx. Rs. 20,000 - Rs. 28,000"
        },
        "hostel": "Central location in Raipur with 6 boys hostels, 2 girls hostels, sports grounds, and dispensary.",
        "placements": "Strong recruitment in mining, steel, power generation, and software development sectors.",
        "official_website": "http://www.nitrr.ac.in",
        "admissions_page": "http://www.nitrr.ac.in/admission.php"
    },
    {
        "id": "nit_hamirpur",
        "name": "National Institute of Technology Hamirpur (NIT Hamirpur)",
        "short_names": ["nit hamirpur", "nith", "hamirpur nit"],
        "category": "NIT",
        "established": 1986,
        "location": "Anu, Hamirpur, Himachal Pradesh - 177005",
        "city": "Hamirpur",
        "state": "Himachal Pradesh",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Himachal Pradesh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Materials Science and Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 24,000 - Rs. 32,000"
        },
        "hostel": "Scenic hill campus with breathtaking Himalayan views, modern pine-shaded hostels, and high-speed Wi-Fi.",
        "placements": "Very active placement season with good participation by software and core tech firms.",
        "official_website": "https://nith.ac.in",
        "admissions_page": "https://nith.ac.in/admissions"
    },
    {
        "id": "nit_goa",
        "name": "National Institute of Technology Goa (NIT Goa)",
        "short_names": ["nit goa", "nitg", "goa nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Cuncolim, South Goa, Goa - 403703",
        "city": "Cuncolim",
        "state": "Goa",
        "region": "West India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "40% quota for Goa, 10% quota for Daman & Diu, Dadra & Nagar Haveli, and Lakshadweep; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 25,000 - Rs. 33,000"
        },
        "hostel": "State-of-the-art permanent campus at Cuncolim inaugurated with modern student accommodations.",
        "placements": "Consistently high placement rate for computer science and electronics graduates.",
        "official_website": "http://www.nitgoa.ac.in",
        "admissions_page": "http://www.nitgoa.ac.in/admissions.html"
    },
    {
        "id": "nit_puducherry",
        "name": "National Institute of Technology Puducherry (NIT Puducherry / NITPY)",
        "short_names": ["nit puducherry", "nitpy", "nit pondicherry", "pondicherry nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Thiruvettakudy, Karaikal, Puducherry - 609609",
        "city": "Karaikal",
        "state": "Puducherry",
        "region": "South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for candidates from Puducherry UT; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Central government NIT tuition waiver scheme applies.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "258-acre permanent campus at Karaikal with ocean-breeze hostels and sporting facilities.",
        "placements": "Good placement trajectory with expanding alumni network and IT company tie-ups.",
        "official_website": "http://www.nitpy.ac.in",
        "admissions_page": "http://www.nitpy.ac.in/admissions"
    },
    {
        "id": "nit_meghalaya",
        "name": "National Institute of Technology Meghalaya (NIT Meghalaya)",
        "short_names": ["nit meghalaya", "nitm", "nit shillong", "shillong nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Bijni Complex, Laitumkhrah, Shillong, Meghalaya - 793003 (Sohra campus underway)",
        "city": "Shillong",
        "state": "Meghalaya",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Meghalaya candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh.",
            "hostel_per_semester": "Approx. Rs. 24,000 - Rs. 32,000"
        },
        "hostel": "Surrounded by pine hills of Shillong with residential hostels and mess facilities.",
        "placements": "Excellent recruitment for CSE and ECE students with national tech brands visiting regularly.",
        "official_website": "http://www.nitm.ac.in",
        "admissions_page": "http://www.nitm.ac.in/admissions"
    },
    {
        "id": "nit_agartala",
        "name": "National Institute of Technology Agartala (NIT Agartala)",
        "short_names": ["nit agartala", "nita", "agartala nit"],
        "category": "NIT",
        "established": 1965,
        "location": "Jirania, West Tripura, Tripura - 799046",
        "city": "Agartala",
        "state": "Tripura",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Tripura candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Production Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition fee remission policy.",
            "hostel_per_semester": "Approx. Rs. 20,000 - Rs. 28,000"
        },
        "hostel": "365-acre verdant campus with extensive residential halls, modern labs, and healthcare centre.",
        "placements": "Steady growth in placement numbers across software companies, core PSU recruitment, and startups.",
        "official_website": "https://www.nita.ac.in",
        "admissions_page": "https://www.nita.ac.in/admissions.aspx"
    },
    {
        "id": "nit_uttarakhand",
        "name": "National Institute of Technology Uttarakhand (NIT Uttarakhand)",
        "short_names": ["nit uttarakhand", "nituk", "uttarakhand nit", "srinagar nit garhwal"],
        "category": "NIT",
        "established": 2009,
        "location": "Srinagar (Garhwal), Pauri Garhwal, Uttarakhand - 246174",
        "city": "Srinagar Garhwal",
        "state": "Uttarakhand",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Uttarakhand candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard central government fee waivers apply.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Nestled in the Garhwal Himalayas along the Alaknanda river valley.",
        "placements": "Growing placement figures with strong student performance in national coding contests.",
        "official_website": "http://www.nituk.ac.in",
        "admissions_page": "http://www.nituk.ac.in/admissions"
    },
    {
        "id": "nit_arunachal_pradesh",
        "name": "National Institute of Technology Arunachal Pradesh (NIT Arunachal Pradesh)",
        "short_names": ["nit arunachal", "nit arunachal pradesh", "nitap"],
        "category": "NIT",
        "established": 2010,
        "location": "Jote, Papum Pare, Arunachal Pradesh - 791113",
        "city": "Jote",
        "state": "Arunachal Pradesh",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Arunachal Pradesh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 29,000"
        },
        "hostel": "Sprawling permanent campus at Jote with Himalayan foothills surroundings and residential hostels.",
        "placements": "Active placement cell securing offers in top IT and core infrastructure companies.",
        "official_website": "http://www.nitap.ac.in",
        "admissions_page": "http://www.nitap.ac.in/admissions"
    },
    {
        "id": "nit_delhi",
        "name": "National Institute of Technology Delhi (NIT Delhi)",
        "short_names": ["nit delhi", "nitd", "delhi nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Plot No. FA7, Zone P1, GT Karnal Road, Bakoli, Delhi - 110036",
        "city": "Delhi",
        "state": "Delhi",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Delhi NCT and Chandigarh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Artificial Intelligence and Data Science (AIDS)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 28,000 - Rs. 36,000"
        },
        "hostel": "Modern permanent campus situated on GT Karnal Road with air-cooled hostels and sports facilities.",
        "placements": "Tremendous location advantage in the National Capital Region with top-tier tech firms offering high CTCs.",
        "official_website": "https://nitdelhi.ac.in",
        "admissions_page": "https://nitdelhi.ac.in/admissions"
    },
    {
        "id": "nit_manipur",
        "name": "National Institute of Technology Manipur (NIT Manipur)",
        "short_names": ["nit manipur", "nitmn", "manipur nit", "imphal nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Langol, Imphal West, Manipur - 795004",
        "city": "Imphal",
        "state": "Manipur",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Manipur candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 20,000 - Rs. 28,000"
        },
        "hostel": "341-acre Langol permanent campus surrounded by lush hills with boys and girls residences.",
        "placements": "Dedicated training and placement cell assisting graduates with campus drives.",
        "official_website": "http://www.nitmanipur.ac.in",
        "admissions_page": "http://www.nitmanipur.ac.in/admission"
    },
    {
        "id": "nit_mizoram",
        "name": "National Institute of Technology Mizoram (NIT Mizoram)",
        "short_names": ["nit mizoram", "nitmz", "mizoram nit", "aizawl nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Chaltlang, Aizawl, Mizoram - 796012",
        "city": "Aizawl",
        "state": "Mizoram",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Mizoram candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Residential campus in Aizawl with comfortable student hostels, mess, and Wi-Fi.",
        "placements": "Good placement offers in IT solutions, consultancy, and core infrastructure.",
        "official_website": "http://www.nitmz.ac.in",
        "admissions_page": "http://www.nitmz.ac.in/admissions"
    },
    {
        "id": "nit_nagaland",
        "name": "National Institute of Technology Nagaland (NIT Nagaland)",
        "short_names": ["nit nagaland", "nitn", "nagaland nit", "dimapur nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Chumukedima, Dimapur, Nagaland - 797103",
        "city": "Chumukedima",
        "state": "Nagaland",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Nagaland candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Electronics and Instrumentation Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 20,000 - Rs. 28,000"
        },
        "hostel": "300-acre permanent campus at Chumukedima with student residences, dining hall, and playgrounds.",
        "placements": "Campus recruitment by leading Indian tech firms, public sectors, and analytics brands.",
        "official_website": "http://www.nitnagaland.ac.in",
        "admissions_page": "http://www.nitnagaland.ac.in/admission"
    },
    {
        "id": "nit_sikkim",
        "name": "National Institute of Technology Sikkim (NIT Sikkim)",
        "short_names": ["nit sikkim", "nitsikkim", "sikkim nit", "ravangla nit"],
        "category": "NIT",
        "established": 2010,
        "location": "Barfung Block, Ravangla, South Sikkim, Sikkim - 737139",
        "city": "Ravangla",
        "state": "Sikkim",
        "region": "North East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Sikkim candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Scenic Ravangla campus at 7,000 feet facing Mount Kanchenjunga with heated accommodations.",
        "placements": "Strong performance in coding competitions and growing placement percentage in IT.",
        "official_website": "http://www.nitsikkim.ac.in",
        "admissions_page": "http://www.nitsikkim.ac.in/admission"
    },
    {
        "id": "nit_andhra_pradesh",
        "name": "National Institute of Technology Andhra Pradesh (NIT Andhra Pradesh)",
        "short_names": ["nit andhra", "nit andhra pradesh", "nit anp", "nitap tadepalligudem"],
        "category": "NIT",
        "established": 2015,
        "location": "Chennai - Srikakulam Highway, Tadepalligudem, West Godavari, Andhra Pradesh - 534101",
        "city": "Tadepalligudem",
        "state": "Andhra Pradesh",
        "region": "South India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Andhra Pradesh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical and Electronics Engineering (EEE)",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering",
            "Biotechnology"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "100% waiver for SC/ST/PwD and income < Rs. 1 Lakh/year.",
            "hostel_per_semester": "Approx. Rs. 25,000 - Rs. 33,000"
        },
        "hostel": "Modern 178-acre permanent campus with newly constructed hostel complexes and sporting amenities.",
        "placements": "Rapidly growing placements with participation by core engineering and software giants.",
        "official_website": "https://www.nitandhra.ac.in",
        "admissions_page": "https://www.nitandhra.ac.in/main/admissions"
    },
    {
        "id": "nit_srinagar",
        "name": "National Institute of Technology Srinagar (NIT Srinagar)",
        "short_names": ["nit srinagar", "nitsri", "srinagar nit", "kashmir nit"],
        "category": "NIT",
        "established": 1960,
        "location": "Hazratbal, Srinagar, Jammu & Kashmir - 190006",
        "city": "Srinagar",
        "state": "Jammu & Kashmir",
        "region": "North India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for Jammu & Kashmir and Ladakh candidates; 50% Other State Quota.",
        "popular_branches": [
            "Computer Science and Engineering (CSE)",
            "Information Technology (IT)",
            "Electronics and Communication Engineering (ECE)",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Chemical Engineering",
            "Metallurgical and Materials Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Central government NIT tuition waiver scheme applies.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "Scenic lakeside campus adjacent to Hazratbal Shrine and Dal Lake with residential student hostels.",
        "placements": "Good placement presence in software engineering, infrastructure development, and PSUs.",
        "official_website": "https://nitsri.ac.in",
        "admissions_page": "https://nitsri.ac.in/Pages/FacultySubList.aspx?nSub=Admissions"
    },
    {
        "id": "iiest_shibpur",
        "name": "Indian Institute of Engineering Science and Technology, Shibpur (IIEST Shibpur)",
        "short_names": ["iiest shibpur", "iiest", "bec shibpur", "shibpur iiest"],
        "category": "NIT",
        "established": 1856,
        "location": "PO Botanic Garden, Shibpur, Howrah, West Bengal - 711103",
        "city": "Howrah",
        "state": "West Bengal",
        "region": "East India",
        "admission_channel": "JEE Main via JoSAA / CSAB Counselling (treated as NIT tier)",
        "entrance_exams": ["JEE Main", "JoSAA Counselling", "CSAB"],
        "home_state_quota": "50% Home State Quota for West Bengal candidates; 50% Other State Quota via JoSAA.",
        "popular_branches": [
            "Computer Science and Technology (CST)",
            "Information Technology (IT)",
            "Electronics and Telecommunication Engineering",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Civil Engineering",
            "Metallurgy and Materials Engineering",
            "Mining Engineering",
            "Aerospace Engineering"
        ],
        "approx_fee": {
            "tuition_per_semester_general": "Rs. 62,500 (General/OBC)",
            "fee_waivers": "Standard MoE tuition remission rules apply.",
            "hostel_per_semester": "Approx. Rs. 22,000 - Rs. 30,000"
        },
        "hostel": "One of India's oldest engineering institutions; sprawling campus with heritage hostels and lake views.",
        "placements": "Very strong alumni base and high recruitment rates across core engineering, R&D, and tech companies.",
        "official_website": "https://www.iiests.ac.in",
        "admissions_page": "https://www.iiests.ac.in/IIEST/Admissions"
    }
]

def main():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(project_root, "backend", "data")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "nits.json")

    data = {
        "_metadata": {
            "title": "All 31 National Institutes of Technology (NITs) + IIEST Shibpur",
            "description": "Comprehensive verified dataset for all 31 NITs across India and IIEST Shibpur",
            "admission_channel": "JEE Main via JoSAA and CSAB counselling",
            "quota_system": "50% Home State Quota (HS) and 50% Other State Quota (OS)",
            "last_updated": "2024-10"
        },
        "colleges": NITS_DATA
    }

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully generated {out_file} with {len(NITS_DATA)} institutions.")

if __name__ == "__main__":
    main()
