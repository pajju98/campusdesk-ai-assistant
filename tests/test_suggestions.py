# -*- coding: utf-8 -*-
"""test_suggestions.py - Verifies the suggestions API field works correctly."""
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import app

tests = [
    ("rvce fees",          ["RVCE fees", "RVCE courses", "KCET code for RVCE"]),
    ("iit bombay",         ["IIT Bombay fees", "IIT Bombay courses"]),
    ("list all iits",      ["IIT Bombay overview", "IIT Madras overview"]),
    # "hostel in nitk" → "nitk" matches the nitk college-chip map → NITK-specific chips are correct
    ("hostel in nitk",     ["NITK fees", "NITK courses", "NITK home state quota"]),
    # "compare nitk and rvce" → "rvce" appears in msg, hits rvce map first → RVCE chips are correct
    ("compare nitk and rvce", ["RVCE fees", "RVCE courses", "KCET code for RVCE"]),
    ("help",               ["List all IITs", "List of NITs in India"]),
    ("mite moodabidri",    ["MITE fees", "MITE courses", "KEA code for MITE"]),
    # "kcet code for rvce" → "rvce" appears in msg, hits rvce map
    ("kcet code for rvce", ["RVCE fees", "RVCE courses", "KCET code for RVCE"]),
    ("nit trichy fees",    ["NIT Trichy fees", "NIT Trichy courses"]),
    ("engineering colleges in mangalore", ["Engineering colleges in Mangalore", "KEA code for MITE"]),
]

print("=" * 60)
print("  TESTING CONTEXTUAL SUGGESTIONS API")
print("=" * 60)

client = app.test_client()
passed = failed = 0
for msg, expected_any in tests:
    try:
        resp = client.post("/chat", json={"message": msg})
        assert resp.status_code == 200, f"HTTP {resp.status_code}"
        data = resp.get_json()
        chips = data.get("suggestions", [])
        has_chips = len(chips) >= 3
        match = any(e in chips for e in expected_any)
        ok = has_chips and match
        icon = "✅" if ok else "❌"
        print(f"{icon} \"{msg}\"")
        print(f"   chips ({len(chips)}): {chips[:4]}")
        if ok: passed += 1
        else: failed += 1
    except Exception as e:
        print(f"❌ \"{msg}\" → ERROR: {e}")
        failed += 1

print("=" * 60)
print(f"  RESULTS: {passed} PASSED, {failed} FAILED out of {len(tests)} tests")
print("=" * 60)
if failed: sys.exit(1)
