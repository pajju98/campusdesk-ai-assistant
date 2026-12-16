# -*- coding: utf-8 -*-
"""
test_mega_dataset.py
Automated test suite verifying the expanded chatbot capability across:
1. All 23 IITs
2. All 31 NITs + IIEST Shibpur
3. 40+ Karnataka Engineering Colleges across 4 regions
4. Official KEA / KCET Code lookups
5. NIT Home State (HS) vs Other State (OS) Quotas
6. Regional and City Filtering
7. Cross-category Comparisons
8. Fuzzy typo and word-order queries
"""

import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from chatbot import get_response, preprocess_query

def strip_html(text):
    return re.sub(r'<[^>]+>', '', text)

tests = [
    # ── 1. IIT Queries ────────────────────────────────────────────────────────
    (
        "IIT Madras Overview",
        "Tell me about IIT Madras",
        ["Indian Institute of Technology Madras", "Chennai", "JEE Advanced"]
    ),
    (
        "IIT Kanpur Fees",
        "fees of iit kanpur",
        ["Fee Information", "Indian Institute of Technology Kanpur"]
    ),
    (
        "IIT Delhi Courses",
        "courses offered by iit delhi",
        ["Courses at", "Indian Institute of Technology Delhi", "B.Tech Branches"]
    ),
    (
        "IIT Bombay Eligibility",
        "eligibility for iit bombay",
        ["Eligibility", "Indian Institute of Technology Bombay", "JEE Advanced"]
    ),
    (
        "List All IITs",
        "list all iits",
        ["All 23 Indian Institutes of Technology", "IIT Bombay", "IIT Delhi", "IIT Madras"]
    ),

    # ── 2. NIT Queries ────────────────────────────────────────────────────────
    (
        "NIT Trichy Overview",
        "Tell me about NIT Trichy",
        ["National Institute of Technology Tiruchirappalli", "Tamil Nadu", "JEE Main"]
    ),
    (
        "NIT Warangal Fees",
        "fees of nit warangal",
        ["Fee Information", "National Institute of Technology Warangal"]
    ),
    (
        "NITK Home State Quota",
        "nit surathkal home state quota",
        ["Home State & Other State Quota", "National Institute of Technology Karnataka", "50%"]
    ),
    (
        "General NIT Quota Explanation",
        "how does home state quota work in nits",
        ["Home State (HS) Quota", "50%", "Other State (OS) Quota"]
    ),
    (
        "List All NITs",
        "list of nits in india",
        ["All 31 National Institutes of Technology", "NIT Trichy", "NITK", "NIT Warangal"]
    ),

    # ── 3. Karnataka Regional & KEA Code Queries ─────────────────────────────
    (
        "RVCE KEA Code Lookup",
        "kcet code for rvce",
        ["KEA / KCET Code", "R.V. College of Engineering", "E005"]
    ),
    (
        "MITE KEA Code Lookup",
        "kea code for mite",
        ["KEA / KCET Code", "Mangalore Institute of Technology", "E142"]
    ),
    (
        "BMSCE KEA Code Lookup",
        "kcet code of bmsce",
        ["KEA / KCET Code", "B.M.S. College of Engineering", "E006"]
    ),
    (
        "MSRIT KEA Code Lookup",
        "what is the code of msrit",
        ["KEA / KCET Code", "Ramaiah Institute of Technology", "E007"]
    ),
    (
        "MITE Moodabidri Overview",
        "mite moodabidri details",
        ["Mangalore Institute of Technology", "Moodabidri", "E142"]
    ),
    (
        "Coastal Karnataka / Mangaluru Filter",
        "engineering colleges in mangalore",
        ["Coastal Karnataka", "MITE", "Sahyadri", "SJEC"]
    ),
    (
        "Udupi Colleges Filter",
        "colleges in udupi",
        ["Coastal Karnataka", "NMAMIT", "MIT", "SMVITM"]
    ),
    (
        "Dakshina Kannada Colleges Filter",
        "colleges in dakshina kannada",
        ["Coastal Karnataka", "Moodabidri", "Mangaluru"]
    ),
    (
        "Bangalore Region Colleges Filter",
        "colleges in bangalore under kcet",
        ["Bengaluru Region", "RVCE", "BMSCE", "MSRIT"]
    ),
    (
        "Mysuru Region Colleges Filter",
        "colleges in mysuru",
        ["Mysuru & South Karnataka", "SJCE", "NIE"]
    ),
    (
        "North Karnataka Colleges Filter",
        "colleges in hubli",
        ["Central & North Karnataka", "KLE Tech"]
    ),

    # ── 4. Cross-Dataset Comparison Queries ──────────────────────────────────
    (
        "NITK vs RVCE Comparison",
        "Compare NITK and RVCE",
        ["Comparison", "National Institute of Technology Karnataka", "R.V. College of Engineering"]
    ),
    (
        "IIT Bombay vs NIT Trichy Comparison",
        "Compare IIT Bombay and NIT Trichy",
        ["Comparison", "Indian Institute of Technology Bombay", "National Institute of Technology Tiruchirappalli"]
    ),
    (
        "MITE vs Sahyadri Comparison",
        "Compare MITE and Sahyadri",
        ["Comparison", "Mangalore Institute of Technology", "Sahyadri College"]
    ),

    # ── 5. Typo & Word-Order Queries ─────────────────────────────────────────
    (
        "Typo: IIT Bombay fee",
        "iit bomby fee",
        ["Fee Information", "Indian Institute of Technology Bombay"]
    ),
    (
        "Typo: NITK Surathkal",
        "nitk surathkl details",
        ["National Institute of Technology Karnataka"]
    ),
    (
        "Typo: Colleges in Mysuru",
        "colledges in mysur",
        ["Engineering Colleges in Mysuru & South Karnataka"]
    ),
    (
        "Word-order 1: RVCE BTech fees",
        "rvce fees structure btech",
        ["Fee Information", "R.V. College of Engineering"]
    ),
    (
        "Word-order 2: RVCE BTech fees swapped",
        "btech fees in rvce",
        ["Fee Information", "R.V. College of Engineering"]
    ),
]

def run_suite():
    print("=" * 75)
    print("  TESTING MEGA DATASET: IITs, NITs, KARNATAKA COLLEGES & KEA CODES")
    print("=" * 75)

    passed = 0
    failed = 0

    for name, user_input, expected_keywords in tests:
        raw_response = get_response(user_input)
        clean_resp = strip_html(raw_response)

        all_matched = all(kw.lower() in clean_resp.lower() for kw in expected_keywords)
        status = "PASS" if all_matched else "FAIL"
        icon = "✅" if all_matched else "❌"

        if all_matched:
            passed += 1
            print(f"{icon} [{status}] {name}")
            print(f"       Input : '{user_input}'")
        else:
            failed += 1
            missing = [kw for kw in expected_keywords if kw.lower() not in clean_resp.lower()]
            print(f"{icon} [{status}] {name}")
            print(f"       Input   : '{user_input}'")
            print(f"       Missing : {missing}")
            print(f"       Response Preview: {clean_resp[:140]}...")

    print("=" * 75)
    print(f"  RESULTS: {passed} PASSED, {failed} FAILED out of {len(tests)} tests")
    print("=" * 75)

    return failed == 0

if __name__ == "__main__":
    success = run_suite()
    sys.exit(0 if success else 1)
