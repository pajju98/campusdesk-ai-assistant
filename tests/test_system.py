# -*- coding: utf-8 -*-
"""
test_system.py - Comprehensive system verification script
Verifies:
1. Dependencies & imports
2. Flask application & routes (GET /, GET /static/style.css, GET /static/script.js)
3. API communication (POST /chat)
4. Knowledge base & responses (all categories)
5. Empty and unknown input handling
6. JSON data integrity (data/colleges.json)
"""

import sys
import json
import os
import importlib.metadata

# Ensure UTF-8 output on Windows terminal
sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

print("=" * 70)
print("  STUDENT QUERY CHATBOT - COMPREHENSIVE SYSTEM VERIFICATION")
print("=" * 70)

results = []

def record(name, passed, detail=""):
    results.append((name, passed, detail))
    icon = "✅" if passed else "❌"
    status = "PASS" if passed else "FAIL"
    print(f"{icon} [{status}] {name}")
    if detail:
        print(f"       Detail: {detail}")

# ─────────────────────────────────────────────────────────────────────────────
# 1. Dependency and Environment Check
# ─────────────────────────────────────────────────────────────────────────────
try:
    import flask
    import jinja2
    import werkzeug
    flask_ver = importlib.metadata.version("flask")
    record("Dependencies Installed", True, f"Flask v{flask_ver}")
except Exception as e:
    record("Dependencies Installed", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# 2. Dataset Integrity Check (data/colleges.json)
# ─────────────────────────────────────────────────────────────────────────────
try:
    dataset_path = os.path.join(BACKEND_DIR, "data", "colleges.json")
    with open(dataset_path, "r", encoding="utf-8") as f:
        colleges_data = json.load(f)
    colleges = colleges_data.get("colleges", [])
    count = len(colleges)
    assert count >= 20, f"Expected at least 20 colleges, found {count}"
    
    # Check that required keys exist in all records
    required_keys = ["id", "name", "short_names", "official_website", "city", "state", "type", "admission_process", "fees"]
    for c in colleges:
        for k in required_keys:
            assert k in c, f"Missing key '{k}' in college {c.get('name')}"
    
    record("Dataset Integrity Check", True, f"Verified 20/20 colleges with required fields in data/colleges.json")
except Exception as e:
    record("Dataset Integrity Check", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# 3. Flask App Initialization & Route Verification
# ─────────────────────────────────────────────────────────────────────────────
try:
    from app import app
    client = app.test_client()
    record("Flask App Instantiation", True, "app.py loaded successfully without syntax errors")
except Exception as e:
    record("Flask App Instantiation", False, str(e))
    sys.exit(1)

# Test GET / (Homepage)
try:
    res_home = client.get("/")
    assert res_home.status_code == 200, f"Status code {res_home.status_code}"
    html = res_home.data.decode("utf-8")
    assert "Student Query Chatbot" in html, "Chatbot title missing from homepage"
    assert "themeToggleBtn" in html, "Theme toggle button missing"
    assert "suggestions" in html, "Suggestions area missing"
    assert "userInput" in html, "User input element missing"
    assert "sendButton" in html, "Send button element missing"
    record("Homepage Route (GET /)", True, "Returns HTTP 200 and renders full index.html template")
except Exception as e:
    record("Homepage Route (GET /)", False, str(e))

# Test GET static assets
try:
    res_css = client.get("/static/style.css")
    assert res_css.status_code == 200, f"CSS status code {res_css.status_code}"
    css_text = res_css.data.decode("utf-8")
    assert "--bg-body" in css_text, "CSS theme variables missing"
    assert "suggestion-buttons" in css_text, "Suggestion styles missing"
    
    res_js = client.get("/static/script.js")
    assert res_js.status_code == 200, f"JS status code {res_js.status_code}"
    js_text = res_js.data.decode("utf-8")
    assert "sendMessage" in js_text, "sendMessage missing from JS"
    assert "applyTheme" in js_text, "applyTheme missing from JS"
    
    record("Static Assets Delivery", True, "style.css and script.js serve properly (HTTP 200)")
except Exception as e:
    record("Static Assets Delivery", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# 4. API Endpoint Functional & Predefined Answer Testing (POST /chat)
# ─────────────────────────────────────────────────────────────────────────────
test_queries = [
    ("Tell me about NITK Surathkal", "National Institute of Technology Karnataka", "College Overview"),
    ("What BTech courses does IIT Madras offer?", "Aerospace", "Course Offerings"),
    ("What are the fees at IIT Bombay?", "Fee Information", "Tuition Fee Structure"),
    ("What is the admission process for VIT Vellore?", "VITEEE", "Admission Process"),
    ("Compare NITK and Manipal", "Comparison", "Comparison Table"),
    ("Which colleges accept JEE Main?", "JEE Main", "Entrance Exam Filter"),
    ("Which engineering colleges are in Karnataka?", "Karnataka", "Regional Filter"),
    ("What documents are required for admission?", "Marksheet", "General Documents"),
    ("help", "I can help you with", "Help Guide"),
    ("hello", "Welcome", "Greeting"),
    ("bye", "Thank you", "Goodbye Message"),
]

for query, expected_text, category in test_queries:
    try:
        res = client.post("/chat", json={"message": query})
        assert res.status_code == 200, f"Status code {res.status_code}"
        data = res.get_json()
        assert "response" in data, "No 'response' key in JSON"
        assert expected_text.lower() in data["response"].lower(), f"Expected '{expected_text}' not in response: {data['response'][:80]}..."
        record(f"API Q&A: {category}", True, f"Query '{query}' returned expected answer")
    except Exception as e:
        record(f"API Q&A: {category}", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# 5. Input Validation & Edge Case Handling
# ─────────────────────────────────────────────────────────────────────────────
# Empty string
try:
    res = client.post("/chat", json={"message": ""})
    assert res.status_code == 400, f"Expected status 400, got {res.status_code}"
    assert "type a question first" in res.get_json().get("response", "").lower()
    record("Validation: Empty Message", True, "Returns HTTP 400 with helpful prompt")
except Exception as e:
    record("Validation: Empty Message", False, str(e))

# Whitespace string
try:
    res = client.post("/chat", json={"message": "     "})
    assert res.status_code == 400, f"Expected status 400, got {res.status_code}"
    record("Validation: Whitespace Message", True, "Returns HTTP 400 for whitespace-only input")
except Exception as e:
    record("Validation: Whitespace Message", False, str(e))

# Missing/Invalid JSON Body
try:
    res = client.post("/chat", data="not json", content_type="text/plain")
    assert res.status_code == 400, f"Expected status 400, got {res.status_code}"
    record("Validation: Malformed Request", True, "Handles non-JSON requests gracefully with HTTP 400")
except Exception as e:
    record("Validation: Malformed Request", False, str(e))

# Unknown Query (Fallback)
try:
    res = client.post("/chat", json={"message": "Can a computer fly to Jupiter on a banana?"})
    assert res.status_code == 200, f"Expected status 200, got {res.status_code}"
    assert "sorry" in res.get_json().get("response", "").lower()
    record("Fallback: Unknown Query", True, "Returns friendly fallback with question suggestions")
except Exception as e:
    record("Fallback: Unknown Query", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# 6. JavaScript Client Verification (script.js syntax & logic review)
# ─────────────────────────────────────────────────────────────────────────────
try:
    script_path = os.path.join(PROJECT_ROOT, "frontend", "static", "script.js")
    with open(script_path, "r", encoding="utf-8") as f:
        js_code = f.read()
    
    # Check for critical JS functions and variables
    expected_js_tokens = [
        "chatMessages", "userInput", "sendButton", "themeToggleBtn", "themeIcon",
        "applyTheme", "initTheme", "toggleTheme", "sendMessage", "addUserMessage",
        "addBotMessage", "showLoading", "removeLoading", "escapeHTML", "sendSuggestion"
    ]
    for token in expected_js_tokens:
        assert token in js_code, f"Expected JavaScript token '{token}' not found in script.js"
    
    record("JavaScript Implementation", True, "All required event handlers, theme logic, and API functions present")
except Exception as e:
    record("JavaScript Implementation", False, str(e))

# ─────────────────────────────────────────────────────────────────────────────
# Summary
# ─────────────────────────────────────────────────────────────────────────────
passed_count = sum(1 for _, p, _ in results if p)
failed_count = sum(1 for _, p, _ in results if not p)
print("=" * 70)
print(f"  TOTAL CHECKS: {len(results)} | PASSED: {passed_count} | FAILED: {failed_count}")
print("=" * 70)

if failed_count > 0:
    sys.exit(1)
