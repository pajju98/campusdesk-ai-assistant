# -*- coding: utf-8 -*-
"""
test_fuzzy.py - Test suite for Fuzzy Matching, Spell Correction & Word-Order Independence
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
    # ── 1. User Prompt Verification Queries ───────────────────────────────────
    (
        "Typo: KCET Admission",
        "admisson procedur in kcet",
        ["Admission Procedure", "KCET", "Karnataka Examinations Authority"]
    ),
    (
        "Typo: MITE Fees",
        "feez of mite colledge",
        ["Mangalore Institute of Technology", "Fee Information"]
    ),
    (
        "Typo: Karnataka Colleges List",
        "top colledges in karnatak",
        ["Engineering Colleges in Karnataka"]
    ),
    (
        "Word-order 1: RVCE Fees",
        "rvce fees",
        ["R.V. College of Engineering", "Fee Information"]
    ),
    (
        "Word-order 2: RVCE Fees (swapped)",
        "what is the fee in rvce",
        ["R.V. College of Engineering", "Fee Information"]
    ),
    (
        "Word-order 1: KCET Documents",
        "documents for verification kcet",
        ["Documents Required", "Verification"]
    ),
    (
        "Word-order 2: KCET Documents (swapped)",
        "kcet verification documents",
        ["Documents Required", "Verification"]
    ),

    # ── 2. Additional Typo & Word-Order Tests ─────────────────────────────────
    (
        "Typo: NITK fees with typo",
        "what is the feez at nitk",
        ["Fee Information", "NITK"]
    ),
    (
        "Word-order: IIT Madras courses",
        "courses offered by iit madras",
        ["Courses at Indian Institute of Technology Madras"]
    ),
    (
        "Typo & Order: VIT eligibility",
        "eligiblity for vit vellor",
        ["Eligibility", "Vellore Institute of Technology"]
    ),
    (
        "Word-order: College comparison",
        "compare manipal and nitk",
        ["Comparison"]
    ),
    (
        "Word-order: College comparison swapped",
        "nitk vs manipal difference",
        ["Comparison"]
    ),
    (
        "Typo: Exam colleges",
        "which colledges accept jee main",
        ["Engineering Colleges accepting JEE Main"]
    ),
]

print("=" * 70)
print("  TESTING FUZZY MATCHING, SPELL CORRECTION & WORD-ORDER INDEPENDENCE")
print("=" * 70)

passed = 0
failed = 0

for name, user_input, expected_keywords in tests:
    corrected_sent, tokens, token_set = preprocess_query(user_input)
    raw_response = get_response(user_input)
    clean_resp = strip_html(raw_response)

    all_matched = all(kw.lower() in clean_resp.lower() for kw in expected_keywords)
    status = "PASS" if all_matched else "FAIL"
    icon = "✅" if all_matched else "❌"

    if all_matched:
        passed += 1
    else:
        failed += 1

    print(f"{icon} [{status}] {name}")
    print(f"       Input     : '{user_input}'")
    print(f"       Corrected : '{corrected_sent}'")
    if not all_matched:
        print(f"       Expected  : {expected_keywords}")
        print(f"       Got       : {clean_resp[:120]}...")
    print()

print("=" * 70)
print(f"  RESULTS: {passed} PASSED, {failed} FAILED out of {len(tests)} tests")
print("=" * 70)

if failed > 0:
    sys.exit(1)
