"""
capture_project_screenshots.py
Captures authentic screenshots of CampusDesk AI using the project's actual
templates, styles, and chatbot engine.
"""

import os
import sys
import subprocess
import time
from chatbot import get_response
from app import _build_suggestions

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "docs", "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(EDGE_PATH):
    EDGE_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def build_chat_html(conversations, theme="dark", title="CampusDesk AI"):
    """
    Builds a standalone HTML page with the exact CSS and HTML structure
    of CampusDesk AI containing specific user-bot conversation turns.
    """
    css_path = os.path.join(BASE_DIR, "static", "style.css").replace("\\", "/")
    
    messages_html = ""
    # Welcome message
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
        
        # User message
        messages_html += f"""
        <div class="message-card user-card">
            <div class="user-bubble">
                <p>{user_text}</p>
                <span class="user-time">10:42 AM</span>
            </div>
        </div>
        """
        
        # Bot message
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

    # Generate suggestion chips based on last query
    chips = _build_suggestions(last_user_query) if last_user_query else [
        "All 23 IITs", "All 31 NITs", "KCET Code for RVCE", "NITK Home State Quota"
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
        /* Allow natural page height for complete full-view screenshot */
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
        print(f"Captured: {os.path.basename(output_image)} ({os.path.getsize(output_image)} bytes)")
        return True
    else:
        print(f"Failed to capture: {os.path.basename(output_image)}")
        return False

def main():
    scenarios = [
        # 1. Homepage in Light Mode
        {
            "name": "homepage_light",
            "theme": "light",
            "queries": [],
            "height": 780
        },
        # 2. Tuition Fee Structure Query (IIT Bombay Fees)
        {
            "name": "chat_fees_dark",
            "theme": "dark",
            "queries": ["What are the fees at IIT Bombay?"],
            "height": 950
        },
        # 3. Comparative Analysis (NITK Surathkal vs RVCE Bangalore)
        {
            "name": "chat_comparison_dark",
            "theme": "dark",
            "queries": ["Compare NITK and RVCE"],
            "height": 1050
        },
        # 4. Official KEA Code Lookup & Regional College Filter
        {
            "name": "chat_kea_regional_dark",
            "theme": "dark",
            "queries": [
                "KCET code for RVCE",
                "Engineering colleges in Mangalore"
            ],
            "height": 1150
        },
        # 5. Full College Overview in Light Mode (MITE Moodabidri details)
        {
            "name": "chat_mite_overview_light",
            "theme": "light",
            "queries": ["Tell me about MITE college"],
            "height": 980
        }
    ]

    for sc in scenarios:
        html_content = build_chat_html(sc["queries"], theme=sc["theme"])
        temp_html_path = os.path.join(SCREENSHOTS_DIR, f"{sc['name']}.html")
        with open(temp_html_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        png_path = os.path.join(SCREENSHOTS_DIR, f"{sc['name']}.png")
        capture_screenshot(temp_html_path, png_path, width=1200, height=sc["height"])

if __name__ == "__main__":
    main()
