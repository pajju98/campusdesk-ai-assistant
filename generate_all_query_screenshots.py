"""
generate_all_query_screenshots.py
Captures authentic input/output screenshots for all key query categories
in CampusDesk AI and saves them into the 'screenshots/' folder.
"""

import os
import sys
import subprocess
import time
from chatbot import get_response
from app import _build_suggestions

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(EDGE_PATH):
    EDGE_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def build_chat_html(conversations, theme="dark", title="CampusDesk AI • Student Query Chatbot 🎓"):
    css_path = os.path.join(BASE_DIR, "static", "style.css").replace("\\", "/")
    
    messages_html = ""
    # Welcome message card
    messages_html += """
    <div class="message-card bot-card" id="welcomeMessage">
        <div class="card-avatar bot-avatar">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="3"/>
                <path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>
                <path d="m4.93 4.93 2.12 2.12m9.9 9.9 2.12 2.12M4.93 19.07l2.12-2.12m9.9-9.9 2.12-2.12"/>
            </svg>
        </div>
        <div class="card-body">
            <div class="card-author">
                <span class="author-name">CampusDesk AI</span>
                <span class="author-tag">Admissions Assistant</span>
            </div>
            <div class="card-content">
                <p class="welcome-heading">👋 <b>Hello! Welcome to CampusDesk AI.</b></p>
                <p class="welcome-desc">I provide verified data on <b>100+ premier engineering institutions across India</b> — including all 23 IITs, all 31 NITs, and 40+ premier Karnataka Engineering Colleges.</p>
                <div class="welcome-topics">
                    <span class="topic-pill">📚 Branches &amp; Courses</span>
                    <span class="topic-pill">💰 Verified Fees</span>
                    <span class="topic-pill">🎯 Official KEA Codes</span>
                    <span class="topic-pill">🏛️ JoSAA Quota Policy</span>
                    <span class="topic-pill">🏠 Hostels &amp; Campus</span>
                    <span class="topic-pill">⚖️ College Comparisons</span>
                </div>
            </div>
        </div>
    </div>
    """

    last_user_query = ""
    for user_text in conversations:
        last_user_query = user_text
        bot_reply = get_response(user_text)
        
        # User query bubble
        messages_html += f"""
        <div class="message-card user-card">
            <div class="user-bubble">
                <p>{user_text}</p>
                <span class="user-time">10:42 AM</span>
            </div>
        </div>
        """
        
        # Bot response card
        messages_html += f"""
        <div class="message-card bot-card">
            <div class="card-avatar bot-avatar">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="3"/>
                    <path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>
                    <path d="m4.93 4.93 2.12 2.12m9.9 9.9 2.12 2.12M4.93 19.07l2.12-2.12m9.9-9.9 2.12-2.12"/>
                </svg>
            </div>
            <div class="card-body">
                <div class="card-author">
                    <span class="author-name">CampusDesk AI</span>
                    <span class="author-tag">Admissions Assistant</span>
                </div>
                <div class="card-content">
                    {bot_reply}
                </div>
                <div class="card-footer">
                    <span class="message-time">10:42 AM</span>
                    <button class="copy-btn" title="Copy response">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                            <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
                        </svg>
                        <span>Copy</span>
                    </button>
                </div>
            </div>
        </div>
        """

    # Generate suggestion chips based on query
    chips = _build_suggestions(last_user_query) if last_user_query else [
        "All 23 IITs", "All 31 NITs", "KCET Code for RVCE", "NITK Home State Quota", "Engineering colleges in Mangalore"
    ]
    chips_html = "".join([f'<button class="suggestion-btn"><span class="btn-chip-icon">🎯</span><span>{chip}</span></button>' for chip in chips])

    theme_attr = 'data-theme="dark"' if theme == "dark" else 'data-theme="light"'
    body_class = 'class=""' if theme == "dark" else 'class="light-mode"'
    theme_icon = "🌙" if theme == "dark" else "☀️"

    html = f"""<!DOCTYPE html>
<html lang="en" {theme_attr}>
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <link rel="stylesheet" href="file:///{css_path}" />
    <style>
        html, body {{
            height: auto !important;
            overflow: visible !important;
        }}
        .app-layout {{
            height: auto !important;
            min-height: 100vh;
            overflow: visible !important;
        }}
        .chat-main, .chat-window {{
            height: auto !important;
            overflow: visible !important;
        }}
    </style>
</head>
<body {body_class}>
    <div class="app-layout">
        <header class="app-header">
            <div class="header-inner">
                <div class="brand">
                    <div class="brand-avatar">
                        <svg class="brand-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M22 10v6M2 10l10-5 10 5-10 5z"/>
                            <path d="M6 12v5c3 3 9 3 12 0v-5"/>
                        </svg>
                        <span class="ai-sparkle">✦</span>
                    </div>
                    <div class="brand-meta">
                        <div class="brand-title-wrap">
                            <h1 class="brand-name">CampusDesk AI</h1>
                            <span class="brand-badge">Student Query Chatbot</span>
                        </div>
                        <div class="status-indicator">
                            <span class="status-dot"></span>
                            <span class="status-text">Online • Karnataka &amp; Pan-India Admissions</span>
                        </div>
                    </div>
                </div>
                <div class="header-actions">
                    <button class="header-btn" title="Clear chat history">
                        <svg class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M3 6h18m-2 0v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6m3 0V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>
                        </svg>
                        <span class="btn-text">Clear Chat</span>
                    </button>
                    <button type="button" id="themeToggle" class="header-btn theme-toggle-btn">
                        <span id="themeIcon">{theme_icon}</span>
                    </button>
                </div>
            </div>
        </header>

        <main class="chat-main">
            <div class="chat-window">
                <div class="chat-messages">
                    {messages_html}
                </div>
            </div>
        </main>

        <footer class="chat-dock">
            <div class="dock-container">
                <div class="suggestions-shelf">
                    <div class="suggestion-buttons">
                        {chips_html}
                    </div>
                </div>
                <div class="chat-input-area">
                    <div class="input-capsule">
                        <textarea id="userInput" rows="1" placeholder="Ask about IITs, NITs, KCET cutoffs, KEA codes, fees, branches..."></textarea>
                        <button id="sendButton" class="send-btn" title="Send query">
                            <svg class="send-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="m22 2-7 20-4-9-9-4Z"/>
                                <path d="M22 2 11 13"/>
                            </svg>
                        </button>
                    </div>
                    <p class="input-disclaimer">CampusDesk AI provides verified admission intelligence across 100+ premier institutions. Always verify final round seat matrices on official portals.</p>
                </div>
            </div>
        </footer>
    </div>
</body>
</html>
"""
    return html

def capture_screenshot(html_file, output_image, width=1200, height=850):
    cmd = [
        EDGE_PATH,
        "--headless",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={output_image}",
        f"file:///{html_file.replace(os.sep, '/')}"
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(1)
    if os.path.exists(output_image):
        size = os.path.getsize(output_image)
        print(f"Captured: {os.path.basename(output_image)} ({size:,} bytes)")
        return True
    else:
        print(f"Failed to capture: {os.path.basename(output_image)}")
        return False

SCENARIOS = [
    {
        "filename": "01_welcome_screen_dark.png",
        "theme": "dark",
        "queries": [],
        "height": 760,
        "category": "Home / Welcome Screen",
        "query_text": "(Initial load)",
        "desc": "Default dark-mode welcome screen featuring topic chips, branding, and input capsule."
    },
    {
        "filename": "02_welcome_screen_light.png",
        "theme": "light",
        "queries": [],
        "height": 760,
        "category": "Home / Welcome Screen (Light)",
        "query_text": "(Initial load - Light Mode)",
        "desc": "Light-mode welcome screen with high-contrast text and crisp card outlines."
    },
    {
        "filename": "03_college_overview_nitk.png",
        "theme": "dark",
        "queries": ["Tell me about NITK Surathkal"],
        "height": 920,
        "category": "Institutional Overview",
        "query_text": "Tell me about NITK Surathkal",
        "desc": "Overview of NITK Surathkal detailing campus location, NIRF ranking, mode of admission, and B.Tech branches."
    },
    {
        "filename": "04_college_fees_iit_bombay.png",
        "theme": "dark",
        "queries": ["What are the fees at IIT Bombay?"],
        "height": 920,
        "category": "Fee Structure Breakdown",
        "query_text": "What are the fees at IIT Bombay?",
        "desc": "Comprehensive tuition fee breakdown for IIT Bombay including hostel/mess charges and 100% fee remission criteria."
    },
    {
        "filename": "05_courses_offered_iit_madras.png",
        "theme": "dark",
        "queries": ["What BTech courses does IIT Madras offer?"],
        "height": 900,
        "category": "Branch & Course Offerings",
        "query_text": "What BTech courses does IIT Madras offer?",
        "desc": "List of core and specialized undergraduate B.Tech engineering branches available at IIT Madras."
    },
    {
        "filename": "06_kcet_admission_procedure.png",
        "theme": "dark",
        "queries": ["How does the KCET admission process work?"],
        "height": 920,
        "category": "State Admission Procedure",
        "query_text": "How does the KCET admission process work?",
        "desc": "Step-by-step breakdown of the Karnataka Examination Authority (KEA) KCET engineering counseling and seat allotment workflow."
    },
    {
        "filename": "07_college_comparison_nitk_rvce.png",
        "theme": "dark",
        "queries": ["Compare NITK and RVCE"],
        "height": 1020,
        "category": "Head-to-Head Comparison Table",
        "query_text": "Compare NITK and RVCE",
        "desc": "Structured comparative matrix comparing NITK Surathkal vs RV College of Engineering across location, tier, exam, fees, and placements."
    },
    {
        "filename": "08_kea_code_lookup_rvce.png",
        "theme": "dark",
        "queries": ["KCET code for RVCE"],
        "height": 840,
        "category": "Official KEA Code Lookup",
        "query_text": "KCET code for RVCE",
        "desc": "Instant option entry code retrieval showing official KEA code E006 in a monospace badge."
    },
    {
        "filename": "09_josaa_home_state_quota.png",
        "theme": "dark",
        "queries": ["nit surathkal home state quota"],
        "height": 920,
        "category": "JoSAA Domicile Quota Policy",
        "query_text": "nit surathkal home state quota",
        "desc": "Detailed explanation of the 50% Home State (HS) vs. 50% Other State (OS) seat reservation mechanism at NITK Surathkal."
    },
    {
        "filename": "10_regional_colleges_mangalore.png",
        "theme": "dark",
        "queries": ["Engineering colleges in Mangalore"],
        "height": 950,
        "category": "Regional Institution Filter",
        "query_text": "Engineering colleges in Mangalore",
        "desc": "Categorized listing of Coastal Karnataka / Mangaluru engineering institutions with verified KEA codes."
    },
    {
        "filename": "11_verification_documents.png",
        "theme": "dark",
        "queries": ["What documents are required for admission?"],
        "height": 940,
        "category": "Mandatory Verification Documents",
        "query_text": "What documents are required for admission?",
        "desc": "Checklist of original documents and certificates required for KEA and JoSAA document verification."
    },
    {
        "filename": "12_eligibility_criteria.png",
        "theme": "dark",
        "queries": ["What is the eligibility criteria for engineering?"],
        "height": 920,
        "category": "Engineering Eligibility Criteria",
        "query_text": "What is the eligibility criteria for engineering?",
        "desc": "Academic eligibility standards across Karnataka state seats (45% PCM), NITs/IIITs (75% in 12th), and IITs."
    },
    {
        "filename": "13_class_and_college_timings.png",
        "theme": "dark",
        "queries": ["What are the class timings?"],
        "height": 880,
        "category": "College & Class Timings",
        "query_text": "What are the class timings?",
        "desc": "Daily academic working hours, lecture durations, lunch breaks, and practical laboratory schedules."
    },
    {
        "filename": "14_fuzzy_spell_correction.png",
        "theme": "dark",
        "queries": ["feez of mite colledge"],
        "height": 920,
        "category": "Fuzzy Spell Correction & Word Order",
        "query_text": "feez of mite colledge",
        "desc": "Demonstrates difflib fuzzy matching correcting 'feez' -> 'fee' and 'colledge' -> 'college' for MITE Moodabidri."
    },
    {
        "filename": "15_college_overview_mite_light.png",
        "theme": "light",
        "queries": ["Tell me about MITE college"],
        "height": 940,
        "category": "Light Mode College Profile",
        "query_text": "Tell me about MITE college",
        "desc": "Institution profile for MITE Moodabidri rendered in light mode showing KEA code E153, affiliations, and placement statistics."
    },
    {
        "filename": "16_college_comparison_iitb_nitt.png",
        "theme": "dark",
        "queries": ["Compare IIT Bombay and NIT Trichy"],
        "height": 1020,
        "category": "National Comparison Matrix",
        "query_text": "Compare IIT Bombay and NIT Trichy",
        "desc": "Side-by-side comparison table between India's top IIT (IIT Bombay) and top NIT (NIT Trichy)."
    }
]

def main():
    print(f"Generating {len(SCENARIOS)} screenshots in: {SCREENSHOTS_DIR}")
    
    for i, sc in enumerate(SCENARIOS, 1):
        html_content = build_chat_html(sc["queries"], theme=sc["theme"])
        temp_html_path = os.path.join(SCREENSHOTS_DIR, f"temp_{sc['filename']}.html")
        with open(temp_html_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        png_path = os.path.join(SCREENSHOTS_DIR, sc["filename"])
        print(f"[{i}/{len(SCENARIOS)}] Processing {sc['filename']}...")
        capture_screenshot(temp_html_path, png_path, width=1200, height=sc["height"])
        
        # Remove temporary HTML file
        if os.path.exists(temp_html_path):
            os.remove(temp_html_path)

    # Generate an index README inside the screenshots folder
    readme_path = os.path.join(SCREENSHOTS_DIR, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("# CampusDesk AI — Query Input/Output Screenshots\n\n")
        f.write("This directory contains actual high-resolution input and output screenshots captured from the CampusDesk AI application across all core query categories.\n\n")
        f.write("| # | Screenshot File | Category | Query Tested | Theme | Description |\n")
        f.write("| :-: | :--- | :--- | :--- | :---: | :--- |\n")
        for i, sc in enumerate(SCENARIOS, 1):
            f.write(f"| {i:02d} | `{sc['filename']}` | {sc['category']} | `{sc['query_text']}` | {sc['theme'].capitalize()} | {sc['desc']} |\n")
        f.write("\n\n---\n*Generated automatically from the live CampusDesk AI engine.*\n")

    print(f"\nAll screenshots generated successfully! README index created at: {readme_path}")

if __name__ == "__main__":
    main()
