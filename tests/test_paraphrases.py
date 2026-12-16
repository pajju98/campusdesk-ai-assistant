# -*- coding: utf-8 -*-
"""
test_paraphrases.py - Semantic Paraphrase Verification Suite
=============================================================
Tests that differently phrased sentences with the same semantic meaning
consistently trigger the same target response via POST /api/chat.

Verification criteria for each group:
  1. No sentence returns the FALLBACK_RESPONSE.
  2. All sentences within the group resolve to the exact same target response.
"""

import os
import sys
import json
import re

# Force UTF-8 output on Windows terminals
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import app
from chatbot import FALLBACK_RESPONSE

# Clean HTML tags to compare snippets cleanly in reporting
def strip_html(text):
    return re.sub(r'<[^>]+>', '', text).strip()

# Semantic Test Groups specified in the objective:
SEMANTIC_GROUPS = {
    "1. Course Fees & Tuition (RVCE / General Fees)": [
        "What is the fee for RVCE?",
        "How much does it cost to study at RV College of Engineering?",
        "Tell me the RVCE fee structure.",
        "RVCE engineering fees per year",
        "Can you share the tuition cost for RVCE B.Tech?",
        "What are the charges for joining RVCE?"
    ],
    "2. KCET Admission Procedure": [
        "How does the KCET admission process work?",
        "What are the steps to get admission through KCET?",
        "Explain the KEA counselling procedure.",
        "How to apply for engineering seats via KCET?",
        "Guide me through KCET seat allotment.",
        "What is the procedure for CET admissions in Karnataka?"
    ],
    "3. Required Verification Documents": [
        "What documents are required for admission?",
        "List of certificates needed for KEA verification.",
        "Which papers should I bring for document verification?",
        "What documents do I need to submit during college admission?",
        "Mandatory certificates for KCET counselling",
        "What all documents must I carry for verification?"
    ],
    "4. Eligibility Requirements": [
        "What is the eligibility criteria for engineering?",
        "Who is eligible for B.Tech admission in Karnataka?",
        "Minimum marks required in 12th for B.E. admission",
        "What qualifications do I need to join engineering?",
        "Am I eligible for KCET engineering seats with 45% in PCM?",
        "What are the passing criteria to apply for B.Tech?"
    ],
    "5. Available Branches & Courses": [
        "What courses do you offer?",
        "Which engineering branches are available?",
        "List of all B.Tech programs offered.",
        "Tell me about the available courses.",
        "What specializations can I study in B.E.?",
        "Which engineering streams can I choose from?"
    ],
    "6. Specific College Profile (MITE Moodabidri)": [
        "Tell me about MITE college.",
        "Give me details of Mangalore Institute of Technology and Engineering.",
        "Where is MITE located and which university is it affiliated to?",
        "Information about MITE Moodabidri.",
        "Overview of MITE Mangalore engineering college."
    ],
    "7. Specific National Institute (NITK Surathkal)": [
        "Tell me about NITK Surathkal.",
        "How can I join National Institute of Technology Karnataka?",
        "Give me details regarding NIT Surathkal.",
        "Admission mode and courses at NITK.",
        "What is NITK Surathkal famous for?"
    ],
    "8. College & Class Timings": [
        "What are the class timings?",
        "What time does college start and end?",
        "Tell me the daily lecture schedule.",
        "What are the working hours of the college?",
        "College timetable and lecture timings"
    ],
    "9. Top Karnataka Colleges List": [
        "Which are the best engineering colleges in Karnataka?",
        "List top 10 colleges in Karnataka.",
        "Suggest good engineering institutions across Karnataka.",
        "Recommend top-rated VTU and autonomous engineering colleges.",
        "Where should I study engineering in Karnataka?"
    ],
    "10. Conversation Exit & Gratitude": [
        "Thanks for the help, bye!",
        "Thank you, that answers my question.",
        "Exit chat.",
        "Goodbye, have a nice day.",
        "That is all for now, thank you."
    ]
}


def run_tests():
    client = app.test_client()

    print("=" * 78)
    print("  STUDENT QUERY CHATBOT - SEMANTIC PARAPHRASE CONSISTENCY TEST SUITE")
    print("=" * 78)

    total_sentences = sum(len(q) for q in SEMANTIC_GROUPS.values())
    total_passed = 0
    total_failed = 0
    group_results = []

    fallback_clean = strip_html(FALLBACK_RESPONSE).lower()

    for group_idx, (group_name, queries) in enumerate(SEMANTIC_GROUPS.items(), 1):
        print(f"\n[{group_idx}/10] Testing {group_name} ({len(queries)} variations)")
        print("-" * 78)

        group_responses = []
        group_errors = []

        # Step 1: Send each query to POST /api/chat
        for q in queries:
            try:
                res = client.post(
                    "/api/chat",
                    data=json.dumps({"message": q}),
                    content_type="application/json"
                )
                if res.status_code != 200:
                    group_errors.append((q, f"HTTP status {res.status_code}"))
                    group_responses.append(None)
                    continue

                data = res.get_json()
                bot_reply = data.get("response", "")
                group_responses.append(bot_reply)

                # Check if it hit the default fallback response
                clean_reply = strip_html(bot_reply).lower()
                if clean_reply == fallback_clean or "didn't quite understand that" in clean_reply:
                    group_errors.append((q, "Triggered FALLBACK_RESPONSE"))

            except Exception as e:
                group_errors.append((q, f"Exception: {str(e)}"))
                group_responses.append(None)

        # Step 2: Determine canonical target response for this group
        # The canonical response is the most frequent non-fallback response
        valid_replies = [r for r in group_responses if r and strip_html(r).lower() != fallback_clean]
        canonical_reply = max(set(valid_replies), key=valid_replies.count) if valid_replies else None

        # Step 3: Check consistency against the canonical reply
        group_pass = True
        for q, reply in zip(queries, group_responses):
            is_pass = False
            fail_reason = ""

            if reply is None:
                fail_reason = "No response"
            elif strip_html(reply).lower() == fallback_clean:
                fail_reason = "Returned FALLBACK"
            elif canonical_reply and reply == canonical_reply:
                is_pass = True
            else:
                fail_reason = "Inconsistent response (mismatched intent)"

            if is_pass:
                total_passed += 1
                print(f"  ✅ [PASS] \"{q}\"")
            else:
                total_failed += 1
                group_pass = False
                print(f"  ❌ [FAIL] \"{q}\" -> {fail_reason}")
                if reply:
                    snippet = strip_html(reply)[:80].replace("\n", " ")
                    print(f"            Got: \"{snippet}...\"")

        group_results.append((group_name, group_pass, len(queries)))

    print("\n" + "=" * 78)
    print("  SUMMARY OF PARAPHRASE CONSISTENCY RESULTS")
    print("=" * 78)
    for gname, gpass, count in group_results:
        status_icon = "✅ PASS" if gpass else "❌ FAIL"
        print(f"  {status_icon:<10} | {gname:<55} ({count} queries)")

    print("-" * 78)
    pct = (total_passed / total_sentences) * 100
    print(f"  TOTAL VARIATIONS: {total_sentences} | PASSED: {total_passed} | FAILED: {total_failed} ({pct:.1f}%)")
    print("=" * 78)

    return total_failed == 0


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
