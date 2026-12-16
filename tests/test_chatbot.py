# -*- coding: utf-8 -*-
"""
test_chatbot_v2.py - Full Test Suite for Upgraded Student Query Chatbot
Run with: python test_chatbot_v2.py
"""
import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from chatbot import get_response

def strip_html(text):
    return re.sub(r'<[^>]+>', '', text)

tests = [
    # College overview queries
    ("NITK overview",                "Tell me about NITK Surathkal",                  "National Institute of Technology Karnataka"),
    ("IISc overview",                "Tell me about IISc Bengaluru",                  "Indian Institute of Science"),
    ("IIT Madras overview",          "Tell me about IIT Madras",                      "Indian Institute of Technology Madras"),
    ("IIT Bombay overview",          "Tell me about IIT Bombay",                      "Indian Institute of Technology Bombay"),
    ("VIT overview",                 "Tell me about VIT Vellore",                     "Vellore Institute of Technology"),
    ("Manipal overview",             "Tell me about MIT Manipal",                     "Manipal Institute of Technology"),

    # Course queries
    ("NITK courses",                 "What BTech courses does NITK offer?",           "Computer Science"),
    ("IIT Madras courses",           "What branches does IIT Madras have?",           "Aerospace"),
    ("IIT Hyderabad branches",       "What programs does IIT Hyderabad offer?",       "Artificial Intelligence"),

    # Fee queries
    ("NITK fees",                    "What are the fees at NITK?",                    "62,500"),
    ("IIT Bombay fees",              "How much does IIT Bombay cost?",                "Fee Information"),
    ("VIT fees",                     "What is the fee for VIT Vellore?",              "Fee Information"),

    # Admission queries
    ("NITK admission",               "What is the admission process for NITK?",       "JEE Main"),
    ("IIT Delhi admission",          "How to apply to IIT Delhi?",                    "JEE Advanced"),
    ("Anna University admission",    "What is the admission process for Anna University?", "TNEA"),
    ("Jadavpur University admission","How to get admission in Jadavpur?",             "WBJEE"),
    ("DTU admission",                "Tell me about DTU Delhi admission",             "JAC Delhi"),

    # Eligibility queries
    ("VIT eligibility",              "What are the eligibility criteria for VIT?",    "60%"),
    ("NIT Trichy eligibility",       "Who is eligible for NIT Trichy?",               "75%"),
    ("Manipal eligibility",          "What marks are required for Manipal?",          "50%"),

    # Hostel queries
    ("IIT Delhi hostel",             "Does IIT Delhi have hostel?",                   "Hostel"),
    ("Manipal hostel",               "What is the hostel fee at Manipal?",            "Hostel"),
    ("COEP hostel",                  "Does COEP Pune have accommodation?",            "Hostel"),

    # Placement queries
    ("IIT Madras placement",         "What are the placements at IIT Madras?",        "placement"),
    ("MIT Manipal placement",        "What is the placement package at Manipal?",     "Placement"),

    # Entrance exam queries
    ("NITK entrance exam",           "Which entrance exam does NITK accept?",         "JEE Main"),
    ("VIT entrance exam",            "What exam is required for VIT?",                "VITEEE"),
    ("BMS entrance exam",            "Which exam to write for BMS College?",          "KCET"),

    # Contact / address / website queries
    ("NITK contact",                 "What is the contact of NITK?",                  "Contact"),
    ("IISc address",                 "What is the address of IISc?",                  "Bengaluru"),
    ("VIT website",                  "What is the official website of VIT?",          "vit.ac.in"),

    # Filter/list queries
    ("Colleges in Karnataka",        "Which engineering colleges are in Karnataka?",  "Karnataka"),
    ("Colleges in Tamil Nadu",       "Which colleges are in Tamil Nadu?",             "Tamil Nadu"),
    ("JEE Main colleges",            "Which colleges accept JEE Main?",               "JEE Main"),
    ("JEE Advanced colleges",        "Which colleges accept JEE Advanced?",           "JEE Advanced"),
    ("KCET colleges",                "Which colleges accept KCET?",                   "Karnataka"),

    # Comparison queries
    ("NITK vs Manipal",              "Compare NITK and Manipal",                      "Comparison"),
    ("IIT Madras vs IIT Bombay",     "Compare IIT Madras and IIT Bombay",             "Comparison"),

    # General queries (from original chatbot)
    ("Documents query",              "What documents are required for admission?",    "Marksheet"),
    ("Help query",                   "help",                                           "can"),
    ("Greeting",                     "hello",                                          "Welcome"),
    ("Goodbye",                      "bye",                                            "Thank you"),

    # Edge cases
    ("Empty message",                "",                                               "Please type"),
    ("Unknown question",             "What is the best food in India?",               "Sorry"),
    ("Ambiguous comparison",         "Compare NITK and XYZ college",                  "second college"),
    ("Capitalization test",          "TELL ME ABOUT IIT KANPUR",                      "Indian Institute of Technology Kanpur"),
    ("Partial name match",           "Tell me about nitc",                            "NIT Calicut"),
]

print("=" * 70)
print("  STUDENT QUERY CHATBOT v2 — FULL TEST SUITE")
print(f"  Testing {len(tests)} cases")
print("=" * 70)

passed, failed = 0, 0
fail_list = []

for name, user_input, expected_fragment in tests:
    response  = get_response(user_input)
    clean     = strip_html(response)
    is_pass   = expected_fragment.lower() in clean.lower()
    status    = "PASS" if is_pass else "FAIL"
    icon      = "✅" if is_pass else "❌"
    passed   += 1 if is_pass else 0
    failed   += 0 if is_pass else 1
    if not is_pass:
        fail_list.append((name, user_input, expected_fragment))

    print(f'{icon} {status}  [{name}]')
    if not is_pass:
        print(f'       Input    : "{user_input}"')
        print(f'       Expected : "{expected_fragment}" — NOT FOUND')
        print(f'       Got      : "{clean[:120]}..."')
    print()

print("=" * 70)
print(f"  Results: {passed} PASSED, {failed} FAILED out of {len(tests)} tests")
print("=" * 70)

if fail_list:
    print("\nFailed tests:")
    for name, inp, exp in fail_list:
        print(f"  - [{name}] Input: '{inp}' | Expected: '{exp}'")
