"""
generate_formal_project_documentation.py
Compiles the complete, professional, publication-quality Project Documentation
in strict black-and-white A4 PDF format according to all university submission guidelines.
Pages are efficiently utilized without unnecessary white space or empty gaps.
All boxes, tables, code snippets, algorithms, and figures stay strictly within margins.
"""

import os
import sys
import base64
import subprocess
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
if not os.path.exists(SCREENSHOTS_DIR):
    SCREENSHOTS_DIR = os.path.join(BASE_DIR, "MinorProject_Prajwal_P_Shettigar")

DOCS_DIR = os.path.join(BASE_DIR, "docs")
os.makedirs(DOCS_DIR, exist_ok=True)

PDF_OUTPUT_PATH = os.path.join(BASE_DIR, "CampusDesk_AI_Project_Documentation.pdf")
HTML_OUTPUT_PATH = os.path.join(DOCS_DIR, "project_documentation_bw.html")

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(EDGE_PATH):
    EDGE_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def get_base64_image(filename):
    filepath = os.path.join(SCREENSHOTS_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            data = f.read()
        b64 = base64.b64encode(data).decode("utf-8")
        return f"data:image/png;base64,{b64}"
    return ""

def build_svg_flowchart():
    return '''
    <div style="text-align: center; margin: 8px auto;">
        <svg width="510" height="520" viewBox="0 0 510 520" xmlns="http://www.w3.org/2000/svg" style="max-width: 100%; height: auto; font-family: 'Times New Roman', Times, serif; font-size: 10pt;">
            <defs>
                <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#000000" />
                </marker>
            </defs>

            <!-- Node 1: User Query Input -->
            <rect x="105" y="8" width="300" height="32" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="29" text-anchor="middle" font-weight="bold">1. User Query (Chat Input / Suggestion Chip)</text>

            <line x1="255" y1="40" x2="255" y2="58" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 2: Flask API Route -->
            <rect x="105" y="58" width="300" height="32" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="79" text-anchor="middle">2. Flask REST Endpoint (POST /api/chat)</text>

            <line x1="255" y1="90" x2="255" y2="108" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 3: Preprocessing & Sanitization -->
            <rect x="105" y="108" width="300" height="34" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="123" text-anchor="middle">3. Text Preprocessing &amp; Sanitization</text>
            <text x="255" y="136" text-anchor="middle" font-size="8.5pt">Lowercasing, Regex Punctuation Removal</text>

            <line x1="255" y1="142" x2="255" y2="160" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 4: Fuzzy Typo Correction -->
            <rect x="105" y="160" width="300" height="34" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="175" text-anchor="middle">4. Fuzzy Typo Correction (difflib)</text>
            <text x="255" y="188" text-anchor="middle" font-size="8.5pt">SequenceMatcher vs 180+ Vocabulary (Cutoff: 0.72)</text>

            <line x1="255" y1="194" x2="255" y2="212" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 5: Synonym Expansion -->
            <rect x="105" y="212" width="300" height="34" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="227" text-anchor="middle">5. Synonym &amp; Root Canonicalization</text>
            <text x="255" y="240" text-anchor="middle" font-size="8.5pt">Map Colloquial Words (charges &rarr; fees, cert &rarr; docs)</text>

            <line x1="255" y1="246" x2="255" y2="265" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Decision Diamond: Entity & Intent Classification -->
            <polygon points="255,265 395,304 255,343 115,304" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="300" text-anchor="middle" font-weight="bold">6. Entity &amp; Intent</text>
            <text x="255" y="313" text-anchor="middle" font-weight="bold">Classification</text>

            <!-- Branch Right: Knowledge Base Lookup -->
            <line x1="395" y1="304" x2="435" y2="304" stroke="#000000" stroke-width="1.5" />
            <line x1="435" y1="304" x2="435" y2="355" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Database Node (Right) -->
            <rect x="360" y="355" width="145" height="62" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" stroke-dasharray="3,3" />
            <text x="432" y="372" text-anchor="middle" font-weight="bold" font-size="9pt">Knowledge Base</text>
            <text x="432" y="385" text-anchor="middle" font-size="8pt">colleges.json (General)</text>
            <text x="432" y="397" text-anchor="middle" font-size="8pt">iits.json (23 IITs)</text>
            <text x="432" y="409" text-anchor="middle" font-size="8pt">nits.json / karnataka.json</text>

            <!-- Connector from DB to Node 7 -->
            <line x1="432" y1="417" x2="432" y2="440" stroke="#000000" stroke-width="1.5" />
            <line x1="432" y1="440" x2="405" y2="440" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Main Path to Node 7 -->
            <line x1="255" y1="343" x2="255" y2="422" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 7: Response & Suggestions Assembly -->
            <rect x="105" y="422" width="300" height="36" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="437" text-anchor="middle">7. Response Formatting &amp; Suggestions</text>
            <text x="255" y="450" text-anchor="middle" font-size="8.5pt">Format HTML Cards &amp; Generate Contextual Chips</text>

            <line x1="255" y1="458" x2="255" y2="478" stroke="#000000" stroke-width="1.5" marker-end="url(#arrow)" />

            <!-- Node 8: Frontend Client DOM Rendering -->
            <rect x="105" y="478" width="300" height="32" rx="3" fill="#ffffff" stroke="#000000" stroke-width="1.5" />
            <text x="255" y="494" text-anchor="middle" font-weight="bold">8. Frontend Rendering (DOM &amp; Chips)</text>
            <text x="255" y="505" text-anchor="middle" font-size="8pt">Render Message Bubble, Copy Button, Scroll Feed</text>
        </svg>
    </div>
    '''

def generate_documentation_html():
    screenshot_names = [
        "01_welcome_screen_dark.png",
        "02_welcome_screen_light.png",
        "03_college_overview_nitk.png",
        "04_college_fees_iit_bombay.png",
        "05_courses_offered_iit_madras.png",
        "06_kcet_admission_procedure.png",
        "07_college_comparison_nitk_rvce.png",
        "08_kea_code_lookup_rvce.png",
        "09_josaa_home_state_quota.png",
        "10_regional_colleges_mangalore.png",
        "11_verification_documents.png",
        "12_eligibility_criteria.png",
        "13_class_and_college_timings.png",
        "14_fuzzy_spell_correction.png",
        "15_college_overview_mite_light.png",
        "16_college_comparison_iitb_nitt.png"
    ]

    img_map = {}
    for name in screenshot_names:
        idx_str = name.split("_")[0]
        img_map[f"__IMG_{idx_str}__"] = get_base64_image(name)

    svg_diagram = build_svg_flowchart()

    html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Minor Project Documentation - CampusDesk AI</title>
    <style>
        /* ── Standard Academic Page Setup ─────────────────────────────────── */
        @page {
            size: A4 portrait;
            margin-top: 1in;
            margin-bottom: 1in;
            margin-left: 1in;
            margin-right: 1in;
            @bottom-center {
                content: counter(page);
                font-family: "Times New Roman", Times, serif;
                font-size: 11pt;
                color: #000000;
            }
        }

        @page :first {
            @bottom-center {
                content: none;
            }
        }

        *, *::before, *::after {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: "Times New Roman", Times, serif;
            font-size: 12pt;
            line-height: 1.45;
            color: #000000;
            background-color: #ffffff;
            text-align: justify;
        }

        /* ── Page Controls & Structure ──────────────────────────────────── */
        .page-break {
            page-break-before: always;
            break-before: page;
        }

        /* ── Cover Page (Strictly 3 Items Only) ─────────────────────────── */
        .cover-page {
            height: 88vh;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
            text-align: center;
            box-sizing: border-box;
            page-break-after: always;
            break-after: page;
        }

        .cover-top {
            font-size: 16pt;
            font-weight: bold;
            letter-spacing: 2px;
            text-transform: uppercase;
            color: #000000;
            margin-top: 60px;
        }

        .cover-title-container {
            max-width: 90%;
            margin: auto 0;
        }

        .cover-title {
            font-size: 20pt;
            font-weight: bold;
            line-height: 1.4;
            color: #000000;
        }

        .cover-author {
            font-size: 16pt;
            font-weight: bold;
            color: #000000;
            margin-bottom: 80px;
        }

        /* ── Headings (Strict Black & White) ────────────────────────────── */
        h1.section-title {
            font-size: 15pt;
            font-weight: bold;
            color: #000000;
            border-bottom: 1.5px solid #000000;
            padding-bottom: 4px;
            margin-top: 14px;
            margin-bottom: 10px;
            text-transform: uppercase;
        }

        h2.subsection-title {
            font-size: 13pt;
            font-weight: bold;
            color: #000000;
            margin-top: 12px;
            margin-bottom: 6px;
        }

        h3.topic-title {
            font-size: 11.5pt;
            font-weight: bold;
            color: #000000;
            margin-top: 8px;
            margin-bottom: 4px;
        }

        p {
            margin-bottom: 8pt;
            text-indent: 0;
        }

        ul, ol {
            margin-left: 24px;
            margin-bottom: 8pt;
        }

        li {
            margin-bottom: 2pt;
        }

        /* ── Academic Tables (Strict Black & White) ─────────────────────── */
        table.academic-table {
            width: 100%;
            max-width: 100%;
            table-layout: fixed;
            word-wrap: break-word;
            border-collapse: collapse;
            margin: 10pt 0;
            font-size: 10pt;
            border: 1.5px solid #000000;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
        }

        table.academic-table th {
            background-color: #ffffff;
            color: #000000;
            font-weight: bold;
            text-align: left;
            padding: 6px 8px;
            border: 1px solid #000000;
            border-bottom: 1.5px solid #000000;
        }

        table.academic-table td {
            padding: 5px 8px;
            border: 1px solid #000000;
            vertical-align: top;
            color: #000000;
            word-wrap: break-word;
            overflow-wrap: break-word;
        }

        /* ── Academic Code Blocks & Algorithms (Strict Box Alignment) ───── */
        .algorithm-box {
            border: 1.5px solid #000000;
            padding: 8px 12px;
            margin: 8pt 0;
            background-color: #ffffff;
            font-size: 9.5pt;
            line-height: 1.35;
            max-width: 100%;
            box-sizing: border-box;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
        }

        .algorithm-header {
            font-weight: bold;
            border-bottom: 1px solid #000000;
            padding-bottom: 4px;
            margin-bottom: 5px;
            text-transform: uppercase;
        }

        .code-snippet {
            border: 1px solid #000000;
            padding: 7px 10px;
            margin: 8pt 0;
            font-family: Consolas, "Courier New", monospace;
            font-size: 8.5pt;
            line-height: 1.3;
            background-color: #ffffff;
            color: #000000;
            white-space: pre-wrap;
            word-wrap: break-word;
            max-width: 100%;
            box-sizing: border-box;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
            overflow-x: hidden;
        }

        /* ── Figures & Screenshots (Contained to Avoid Overflow) ────────── */
        .figure-container {
            margin: 6pt 0 10pt 0;
            text-align: center;
            max-width: 100%;
            box-sizing: border-box;
            page-break-inside: avoid !important;
            break-inside: avoid !important;
        }

        .figure-image {
            max-width: 86%;
            max-height: 250px;
            width: auto;
            height: auto;
            border: 1px solid #000000;
            display: block;
            margin: 0 auto 4px auto;
            box-sizing: border-box;
        }

        .figure-caption {
            font-size: 10pt;
            font-weight: bold;
            color: #000000;
            margin-bottom: 2px;
            text-align: center;
        }

        .figure-desc {
            font-size: 9pt;
            color: #000000;
            text-align: justify;
            margin: 2px 18px 4px 18px;
            line-height: 1.3;
        }

        /* ── Table of Contents ─────────────────────────────────────────── */
        .toc-list {
            list-style-type: none;
            margin-left: 0;
            padding: 0;
            margin-top: 10pt;
        }

        .toc-item {
            display: flex;
            justify-content: space-between;
            padding: 3px 0;
            font-size: 10.5pt;
            border-bottom: 1px dotted #000000;
        }

        .toc-item strong {
            color: #000000;
        }

        .toc-subitem {
            display: flex;
            justify-content: space-between;
            padding: 2px 0 2px 16px;
            font-size: 10pt;
            border-bottom: 1px dotted #777777;
            color: #000000;
        }
    </style>
</head>
<body>

    <!-- ═══════════════════════════════════════════════════════════════════════
         COVER PAGE (CONTAINS ONLY THE THREE MANDATORY ITEMS)
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="cover-page">
        <div class="cover-top">
            MINOR PROJECT
        </div>

        <div class="cover-title-container">
            <h1 class="cover-title">CampusDesk AI: Student Query Chatbot for Engineering Admissions</h1>
        </div>

        <div class="cover-author">
            Prajwal.P.Shettigar
        </div>
    </div>

    <!-- ═══════════════════════════════════════════════════════════════════════
         TABLE OF CONTENTS
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">Table of Contents</h1>

    <div class="toc-list">
        <div class="toc-item"><strong>1. Project Title &amp; Description</strong><span>3</span></div>
        <div class="toc-subitem">1.1 Exact Project Title<span>3</span></div>
        <div class="toc-subitem">1.2 Project Description &amp; Purpose<span>3</span></div>

        <div class="toc-item"><strong>2. Problem Statement</strong><span>3</span></div>
        <div class="toc-subitem">2.1 The Engineering Admission Crisis<span>3</span></div>
        <div class="toc-subitem">2.2 Challenges in Existing Systems<span>3</span></div>
        <div class="toc-subitem">2.3 Justification for Proposed Solution<span>4</span></div>

        <div class="toc-item"><strong>3. Project Objectives</strong><span>4</span></div>
        <div class="toc-subitem">3.1 Functional Objectives<span>4</span></div>
        <div class="toc-subitem">3.2 Technical Objectives<span>4</span></div>

        <div class="toc-item"><strong>4. Tools and Technologies Used</strong><span>5</span></div>
        <div class="toc-subitem">4.1 Core Technologies Table<span>5</span></div>
        <div class="toc-subitem">4.2 Justification of Selected Stack<span>5</span></div>

        <div class="toc-item"><strong>5. System Flow and Algorithmic Architecture</strong><span>6</span></div>
        <div class="toc-subitem">5.1 Step-by-Step Processing Pipeline<span>6</span></div>
        <div class="toc-subitem">5.2 System Architecture Diagram<span>6</span></div>
        <div class="toc-subitem">5.3 Tokenization &amp; Fuzzy Spell Correction Algorithm<span>7</span></div>
        <div class="toc-subitem">5.4 Word-Order Independent Intent Matching Algorithm<span>7</span></div>
        <div class="toc-subitem">5.5 Dynamic Contextual Suggestion Generation Algorithm<span>8</span></div>

        <div class="toc-item"><strong>6. Implementation Steps and Source Code Analysis</strong><span>8</span></div>
        <div class="toc-subitem">6.1 Knowledge Base Loading &amp; Modular Structure (chatbot.py)<span>8</span></div>
        <div class="toc-subitem">6.2 Natural Language Preprocessing &amp; Entity Extraction<span>8</span></div>
        <div class="toc-subitem">6.3 Intent Routing &amp; Response Formation Engine<span>9</span></div>
        <div class="toc-subitem">6.4 Flask Web Server &amp; RESTful API (app.py)<span>9</span></div>
        <div class="toc-subitem">6.5 Responsive Frontend Controller &amp; Dual Theming<span>10</span></div>

        <div class="toc-item"><strong>7. Output Verification and Project Screenshots</strong><span>10</span></div>
        <div class="toc-subitem">Figure 7.1: Welcome Interface (Dark) &amp; Figure 7.2: Welcome (Light)<span>11</span></div>
        <div class="toc-subitem">Figure 7.3: Institutional Overview &amp; Figure 7.4: Fee Structure<span>12</span></div>
        <div class="toc-subitem">Figure 7.5: Branch Offerings &amp; Figure 7.6: KCET Procedure<span>13</span></div>
        <div class="toc-subitem">Figure 7.7: Comparative Evaluation &amp; Figure 7.8: Official KEA Code Lookup<span>14</span></div>
        <div class="toc-subitem">Figure 7.9: JoSAA Quota Guidance &amp; Figure 7.10: Regional Filter<span>15</span></div>
        <div class="toc-subitem">Figure 7.11: Verification Checklist &amp; Figure 7.12: Eligibility Standards<span>16</span></div>
        <div class="toc-subitem">Figure 7.13: College Timings Query &amp; Figure 7.14: Typo Tolerance<span>17</span></div>
        <div class="toc-subitem">Figure 7.15: Light Mode Profile (MITE) &amp; Figure 7.16: National Comparison<span>18</span></div>

        <div class="toc-item"><strong>8. Conclusion and Future Scope</strong><span>18</span></div>
        <div class="toc-subitem">8.1 Project Summary &amp; Objective Fulfillment<span>18</span></div>
        <div class="toc-subitem">8.2 Actual Implementation Results<span>18</span></div>
        <div class="toc-subitem">8.3 Known System Limitations &amp; Future Scope<span>18</span></div>
    </div>

    <!-- ═══════════════════════════════════════════════════════════════════════
         1. PROJECT TITLE & DESCRIPTION
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">1. Project Title &amp; Description</h1>

    <h2 class="subsection-title">1.1 Exact Project Title</h2>
    <p>
        The official, exact title of the project is:
    </p>
    <div class="algorithm-box" style="text-align: center; font-size: 11pt; font-weight: bold;">
        CampusDesk AI: Student Query Chatbot for Engineering Admissions
    </div>

    <h2 class="subsection-title">1.2 Project Description &amp; Purpose</h2>
    <p>
        <strong>CampusDesk AI</strong> is a domain-specialized, high-performance web conversational application engineered to guide students, parents, and academic counselors through undergraduate engineering admissions in India. The application specifically focuses on the centralized counseling mechanisms of the <strong>Joint Seat Allocation Authority (JoSAA)</strong>, the <strong>Central Seat Allocation Board (CSAB)</strong>, and the <strong>Karnataka Examination Authority (KEA / KCET)</strong>.
    </p>
    <p>
        Built using Python and the Flask framework on the backend paired with responsive vanilla JavaScript and CSS3 on the frontend, the system functions entirely on a local rule-and-fuzzy-matching natural language processing engine. It indexes and correlates authoritative data across <strong>all 23 Indian Institutes of Technology (IITs)</strong>, <strong>all 31 National Institutes of Technology (NITs + IIEST Shibpur)</strong>, and <strong>over 40 premier Karnataka engineering colleges</strong> across four distinct geographic regions.
    </p>
    <p>
        The core purpose of CampusDesk AI is to resolve critical informational bottlenecks during counseling rounds without relying on paid commercial cloud APIs (such as OpenAI GPT or Google Gemini). By maintaining zero external API dependencies, the system eliminates per-query billing costs, immune to internet downtimes, protects student privacy, and prevents algorithmic hallucinations by returning only verified institutional facts.
    </p>

    <!-- ═══════════════════════════════════════════════════════════════════════
         2. PROBLEM STATEMENT
    ═══════════════════════════════════════════════════════════════════════ -->
    <h1 class="section-title">2. Problem Statement</h1>

    <h2 class="subsection-title">2.1 The Engineering Admission Crisis</h2>
    <p>
        Every academic year, over 1.5 million students across India appear for national and state-level engineering entrance examinations, notably JEE Main, JEE Advanced, KCET, and COMEDK UGET. Following the announcement of examination ranks, students enter a highly compressed, high-stakes centralized counseling window to submit their college and branch preference lists (option entry).
    </p>
    <p>
        Centralized admission counseling requires parents and candidates to evaluate hundreds of prospective permutations involving tuition fee commitments, hostel accommodation charges, branch specializations, accreditation grades, regional reservation quotas, and official institutional codes. Because counseling choices are legally binding and directly dictate future academic trajectories, erroneous selections result in irreversible seat forfeitures or immense financial burdens.
    </p>

    <h2 class="subsection-title">2.2 Challenges in Existing Systems</h2>
    <p>
        Existing informational channels suffer from widespread structural deficiencies:
    </p>
    <ul>
        <li><strong>Data Fragmentation across Administrative Portals:</strong> Critical counseling criteria, fee concessions, and hostel policies are buried deep inside multi-page PDF notifications, government gazettes, and poorly indexed university portals that are challenging to navigate on mobile devices.</li>
        <li><strong>Overwhelmed Helpdesk Infrastructure:</strong> State counseling helplines (such as KEA helpdesks) receive tens of thousands of simultaneous telephone calls during option entry periods, leading to unresponsive lines, dropped calls, and severe user panic.</li>
        <li><strong>Misleading Aggregator Blogs &amp; Ad Portals:</strong> Commercial education portals prioritize lead generation and paid sponsored listings over factual accuracy. They frequently showcase outdated fee schedules, obsolete cutoff ranks, or biased institutional comparisons.</li>
        <li><strong>Complexity of Quota Policies:</strong> Candidates routinely confuse home state domicile rules, such as the mandatory 50% Home State (HS) vs. 50% Other State (OS) seat distribution in NITs (e.g., NITK Surathkal reserving half its seats for Karnataka candidates), or KEA's strict seven-year rural and Kannada-medium documentation requirements.</li>
    </ul>

    <h2 class="subsection-title">2.3 Justification for Proposed Solution</h2>
    <p>
        There is a critical need for an automated, zero-latency, domain-specialized digital counselor that delivers instantaneous, factual, and structured answers. CampusDesk AI fulfills this requirement by executing entirely on lightweight Python pattern matching and standard library <code>difflib</code> fuzzy string comparison. It guarantees 100% truthful data retrieval, supports spelling error correction, and operates completely offline on commodity server hardware without incurring ongoing API token expenses.
    </p>

    <!-- ═══════════════════════════════════════════════════════════════════════
         3. PROJECT OBJECTIVES
    ═══════════════════════════════════════════════════════════════════════ -->
    <h1 class="section-title">3. Project Objectives</h1>

    <h2 class="subsection-title">3.1 Functional Objectives</h2>
    <p>
        The primary functional capabilities implemented within CampusDesk AI include:
    </p>
    <ul>
        <li><strong>Pan-India &amp; State Institution Coverage:</strong> Provide instantaneous, verified information for 100+ premier colleges, covering all 23 IITs, 31 NITs, and 40+ accredited Karnataka institutions.</li>
        <li><strong>KEA Option Entry Code Retrieval:</strong> Deliver immediate lookups of official Karnataka Examination Authority alphanumeric codes (e.g., RVCE &rarr; <code>E005</code>, MITE &rarr; <code>E142</code>) to ensure error-free state counseling option entry.</li>
        <li><strong>Fee Structure &amp; Concession Transparency:</strong> Present clear breakdowns of annual tuition fees, hostel/mess charges, and official waiver policies (e.g., full tuition remission for SC/ST/PwD candidates at IITs and NITs).</li>
        <li><strong>Side-by-Side Comparative Matrices:</strong> Generate structured comparison tables contrasting two institutions across location, tier, entrance channel, fee range, and notable branches (e.g., comparing NITK Surathkal with RVCE Bangalore).</li>
        <li><strong>Counseling &amp; Eligibility Guidance:</strong> Detail step-by-step documentation checklists, 12th standard subject percentage requirements (PCM 45% for Karnataka general merit; 75% for JEE/JoSAA), and domicile quota mechanisms.</li>
    </ul>

    <h2 class="subsection-title">3.2 Technical Objectives</h2>
    <p>
        The technical and architectural goals achieved by the system include:
    </p>
    <ul>
        <li><strong>Zero Paid API Dependency:</strong> Eliminate reliance on external cloud AI vendors, ensuring zero recurring operational costs and total data privacy.</li>
        <li><strong>Fuzzy Spelling Error Tolerance:</strong> Integrate Python standard library <code>difflib.get_close_matches</code> against an admission domain vocabulary to automatically correct phonetic typos (e.g., "feez" &rarr; "fees", "admisson" &rarr; "admission", "rvce colledge" &rarr; "RVCE").</li>
        <li><strong>Word-Order Independence:</strong> Implement token-set and Bag-of-Words intersection logic to recognize user intent regardless of sentence permutations (e.g., "what is the fee for rvce" &equiv; "rvce btech fees").</li>
        <li><strong>Sub-15ms Execution Latency:</strong> Maintain sub-15ms processing speed per query without requiring GPU acceleration.</li>
        <li><strong>Modern Responsive User Interface:</strong> Construct a mobile-optimized web UI with 100dvh viewport handling, local-storage-persisted dual theme switching (dark/light), message copy buttons, and dynamic contextual suggestion chips.</li>
    </ul>

    <!-- ═══════════════════════════════════════════════════════════════════════
         4. TOOLS AND TECHNOLOGIES USED
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">4. Tools and Technologies Used</h1>

    <p>
        Every tool, programming language, framework, and library incorporated into CampusDesk AI was selected specifically to guarantee zero-latency execution, local independence, and seamless cross-platform usability.
    </p>

    <table class="academic-table">
        <thead>
            <tr>
                <th style="width: 24%;">Technology</th>
                <th style="width: 24%;">Category</th>
                <th style="width: 52%;">Role &amp; Specific Purpose in Project</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Python 3.12</strong></td>
                <td>Programming Language</td>
                <td>Powers backend logic, text sanitization, tokenization, fuzzy spell correction, entity disambiguation, and automated verification test suites.</td>
            </tr>
            <tr>
                <td><strong>Flask 3.0.3</strong></td>
                <td>Web Framework</td>
                <td>Lightweight WSGI framework providing HTTP request dispatching, JSON serialization via <code>jsonify</code>, static file delivery, and Jinja2 rendering.</td>
            </tr>
            <tr>
                <td><strong>difflib (Std Lib)</strong></td>
                <td>NLP &amp; Pattern Matching</td>
                <td>Executes Gestalt Pattern Matching via <code>get_close_matches</code> and <code>SequenceMatcher</code> to calculate string similarity ratios for typo correction.</td>
            </tr>
            <tr>
                <td><strong>JSON (Modular)</strong></td>
                <td>Data Persistence</td>
                <td>Hierarchical file structures (<code>colleges.json</code>, <code>iits.json</code>, <code>nits.json</code>, <code>karnataka_engineering.json</code>) loaded in-memory for zero-latency lookups.</td>
            </tr>
            <tr>
                <td><strong>Vanilla JS (ES6+)</strong></td>
                <td>Frontend Client Logic</td>
                <td>Manages asynchronous HTTP fetch requests to <code>/api/chat</code>, dynamic DOM creation, clipboard interactions, auto-scrolling, and local state persistence.</td>
            </tr>
            <tr>
                <td><strong>HTML5 &amp; CSS3</strong></td>
                <td>UI &amp; Styling</td>
                <td>Semantic layout markup, dynamic <code>100dvh</code> dynamic viewport management, CSS custom properties (variables), Flexbox, and CSS Grid layout structures.</td>
            </tr>
            <tr>
                <td><strong>Web Storage API</strong></td>
                <td>Client Persistence</td>
                <td>Preserves user dark/light mode preference across page refreshes via <code>localStorage.setItem()</code>, preventing theme flashing during page loads.</td>
            </tr>
            <tr>
                <td><strong>PowerShell &amp; Bash</strong></td>
                <td>Testing &amp; Automation</td>
                <td>Orchestrates automated unit testing, paraphrase regression suites, and headless browser compilation of project documentation.</td>
            </tr>
        </tbody>
    </table>

    <!-- ═══════════════════════════════════════════════════════════════════════
         5. SYSTEM FLOW AND ALGORITHMIC ARCHITECTURE
    ═══════════════════════════════════════════════════════════════════════ -->
    <h1 class="section-title">5. System Flow and Algorithmic Architecture</h1>

    <h2 class="subsection-title">5.1 Step-by-Step Processing Pipeline</h2>
    <p>
        The lifecycle of a user query in CampusDesk AI proceeds through eight distinct sequential phases:
    </p>
    <ol>
        <li><strong>Payload Reception &amp; Validation:</strong> The Flask web server intercepts an incoming HTTP POST request at <code>/api/chat</code>. It verifies that the JSON payload contains a non-empty string under the key <code>message</code>.</li>
        <li><strong>Text Sanitization:</strong> The raw query string is stripped of leading and trailing whitespace, converted entirely to lowercase, and filtered with regular expression patterns to remove punctuation symbols while preserving alpha-numeric tokens.</li>
        <li><strong>Tokenization &amp; Fuzzy Spell Correction:</strong> The sanitized string is split into individual word tokens. Each word is compared against an indexed 180+ token admission vocabulary using <code>difflib.get_close_matches</code> at a similarity cutoff of 0.72. Misspelled words (e.g., "admisson", "feez") are automatically replaced with their canonical roots.</li>
        <li><strong>Synonym Expansion:</strong> Colloquial and regional terms are translated into standardized domain keywords using an internal synonym dictionary (e.g., "charges" &rarr; "fees", "papers" &rarr; "documents", "counselling" &rarr; "admission").</li>
        <li><strong>College Entity Extraction:</strong> The token sequence is evaluated against an alias map containing official abbreviations (e.g., "rvce", "bmsce", "nitk", "iitb") and primary college names to extract target institution IDs.</li>
        <li><strong>Hierarchical Intent Classification:</strong> The system classifies user intent through a prioritized decision tree: Cross-College Comparisons &gt; KEA Code Lookups &gt; JoSAA Quota Policies &gt; Regional College Filters &gt; Specific College Queries (Fees/Courses/Overview) &gt; General Admission Procedures &gt; Fallback Guidance.</li>
        <li><strong>Response Formatting &amp; Dynamic Suggestions:</strong> Structured HTML cards containing badges, bullet points, and monospace code blocks are assembled from in-memory JSON data. Concurrently, <code>_build_suggestions()</code> generates 4 to 6 contextual quick-reply chips based on the identified intent.</li>
        <li><strong>JSON Response &amp; DOM Rendering:</strong> The server returns a JSON response containing <code>reply</code>, <code>suggestions</code>, and <code>success: true</code>. The client JavaScript parses the payload, renders user and bot message bubbles, binds copy-to-clipboard handlers, and updates the suggestion shelf.</li>
    </ol>

    <h2 class="subsection-title">5.2 System Architecture Diagram</h2>
    <p>
        The following black-and-white architectural flowchart illustrates the end-to-end dataflow and component interactions within CampusDesk AI, strictly formatted within page margins:
    </p>

    __DIAGRAM__

    <h2 class="subsection-title">5.3 Tokenization &amp; Fuzzy Spell Correction Algorithm</h2>
    <p>
        To prevent query failures caused by student typing mistakes, CampusDesk AI employs Gestalt Pattern Matching implemented via Python's standard <code>difflib</code> module.
    </p>

    <div class="algorithm-box">
        <div class="algorithm-header">Algorithm 5.1: Token Sanitization and Fuzzy Spell Correction</div>
        <p><strong>Input:</strong> Raw query string Q_raw, Vocabulary list V, Similarity threshold tau = 0.72</p>
        <p><strong>Output:</strong> Normalized, spell-corrected token list T_clean</p>
        <ol style="margin-left: 20px; font-size: 9pt;">
            <li>Convert Q_raw to lowercase: Q_lower &larr; lowercase(Q_raw)</li>
            <li>Remove punctuation using regex pattern: Q_sanitized &larr; regex_replace(Q_lower, "[^a-zA-Z0-9 ]", "")</li>
            <li>Split Q_sanitized by whitespace into tokens: T_raw &larr; split(Q_sanitized)</li>
            <li>Initialize empty list T_clean &larr; []</li>
            <li><strong>For each</strong> token t in T_raw <strong>do</strong>:
                <ol style="list-style-type: lower-alpha; margin-left: 16px;">
                    <li><strong>If</strong> t in V <strong>then</strong> append t to T_clean</li>
                    <li><strong>Else</strong>:
                        <br>&nbsp;&nbsp;&nbsp;&nbsp;Find closest matches: M &larr; difflib.get_close_matches(t, V, n=1, cutoff=tau)
                        <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>If</strong> M is not empty <strong>then</strong> append M[0] to T_clean
                        <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>Else</strong> append t to T_clean
                    </li>
                </ol>
            </li>
            <li><strong>Return</strong> T_clean</li>
        </ol>
    </div>

    <h2 class="subsection-title">5.4 Word-Order Independent Intent Matching Algorithm</h2>
    <p>
        Students express inquiries using varied syntactic structures. CampusDesk AI leverages token-set intersection to decouple intent detection from rigid word positioning.
    </p>

    <div class="algorithm-box">
        <div class="algorithm-header">Algorithm 5.2: Word-Order Independent Intent Matching</div>
        <p><strong>Input:</strong> Normalized token set S_tokens, College Entity List E, Intent Trigger Dictionary D_intents</p>
        <p><strong>Output:</strong> Matched Intent I and Formatted Response R</p>
        <ol style="margin-left: 20px; font-size: 9pt;">
            <li>Extract trigger categories: F &larr; fee keywords, C &larr; course keywords, K &larr; kea keywords</li>
            <li><strong>If</strong> count(E) == 2 and ("compare" in S_tokens or "vs" in S_tokens) <strong>then</strong>:
                <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>Return</strong> INTENT_COMPARISON, generate_comparison_table(E[0], E[1])
            </li>
            <li><strong>If</strong> count(E) &ge; 1 <strong>then</strong>:
                <ol style="list-style-type: lower-alpha; margin-left: 16px;">
                    <li><strong>If</strong> S_tokens intersects K <strong>then</strong> <strong>Return</strong> INTENT_KEA_CODE, get_kea_code(E[0])</li>
                    <li><strong>If</strong> S_tokens intersects F <strong>then</strong> <strong>Return</strong> INTENT_FEES, get_fee_structure(E[0])</li>
                    <li><strong>If</strong> S_tokens intersects C <strong>then</strong> <strong>Return</strong> INTENT_COURSES, get_courses(E[0])</li>
                    <li><strong>Else</strong> <strong>Return</strong> INTENT_OVERVIEW, get_overview(E[0])</li>
                </ol>
            </li>
            <li><strong>If</strong> S_tokens intersects regional_keywords <strong>then</strong>:
                <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>Return</strong> INTENT_REGIONAL, get_regional_colleges(S_tokens)
            </li>
            <li><strong>Return</strong> INTENT_GENERAL_OR_FALLBACK, resolve_general_faq(S_tokens)</li>
        </ol>
    </div>

    <h2 class="subsection-title">5.5 Dynamic Contextual Suggestion Generation Algorithm</h2>
    <p>
        Following every response, the system constructs 4 to 6 follow-up prompt chips relevant to the identified entity and subject domain.
    </p>

    <div class="algorithm-box">
        <div class="algorithm-header">Algorithm 5.3: Contextual Dynamic Suggestion Generator</div>
        <p><strong>Input:</strong> Active Intent I, Identified College Entity E, Suggestion Pool P</p>
        <p><strong>Output:</strong> Suggestion Chip List L_suggestions</p>
        <ol style="margin-left: 20px; font-size: 9pt;">
            <li>Initialize empty list L_suggestions &larr; []</li>
            <li><strong>If</strong> E is valid <strong>then</strong>:
                <br>&nbsp;&nbsp;&nbsp;&nbsp;Extract college name string N &larr; E['name']
                <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>If</strong> I == INTENT_OVERVIEW <strong>then</strong> append ["Fees of " + N, "Courses in " + N, "KCET code for " + N]
                <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>If</strong> I == INTENT_FEES <strong>then</strong> append ["Courses in " + N, "Compare " + N + " and RVCE", "Hostel fees in " + N]
                <br>&nbsp;&nbsp;&nbsp;&nbsp;<strong>If</strong> I == INTENT_COURSES <strong>then</strong> append ["Fee structure for " + N, "Admission eligibility", "Placements in " + N]
            </li>
            <li><strong>Else</strong>:
                <br>&nbsp;&nbsp;&nbsp;&nbsp;Append general discovery chips: ["Colleges in Bangalore", "Engineering colleges in Mangalore", "KCET admission process", "Documents required for verification"]
            </li>
            <li>Trim L_suggestions to maximum length 6; <strong>Return</strong> L_suggestions</li>
        </ol>
    </div>

    <!-- ═══════════════════════════════════════════════════════════════════════
         6. IMPLEMENTATION STEPS AND SOURCE CODE ANALYSIS
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">6. Implementation Steps and Source Code Analysis</h1>

    <h2 class="subsection-title">6.1 Knowledge Base Loading &amp; Modular Structure (chatbot.py)</h2>
    <p>
        The admission data is structured into four independent JSON repositories located in the <code>data/</code> directory. During server startup, <code>chatbot.py</code> aggregates these sources into an in-memory dictionary and constructs optimized lookup maps.
    </p>

    <div class="code-snippet">def load_data():
    \"\"\"Loads and aggregates all modular college datasets into memory.\"\"\"
    global COLLEGES, COLLEGE_LOOKUP, ALIAS_MAP
    COLLEGES = {}
    datasets = ["data/colleges.json", "data/iits.json", "data/nits.json", "data/karnataka_engineering.json"]
    for path in datasets:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                COLLEGES.update(data)
    for cid, info in COLLEGES.items():
        COLLEGE_LOOKUP[cid.lower()] = cid
        COLLEGE_LOOKUP[info["name"].lower()] = cid
        for alias in info.get("aliases", []):
            ALIAS_MAP[alias.lower()] = cid</div>

    <h2 class="subsection-title">6.2 Natural Language Preprocessing &amp; Entity Extraction</h2>
    <p>
        The preprocessing module sanitizes inputs and executes fuzzy token substitution against the domain vocabulary before checking for college entities.
    </p>

    <div class="code-snippet">def normalize_text(text):
    \"\"\"Sanitizes text, applies fuzzy spell correction, and expands synonyms.\"\"\"
    text = text.lower().strip()
    text = re.sub(r'[^\\w\\s]', ' ', text)
    tokens = text.split()
    corrected = []
    for token in tokens:
        token = fuzzy_correct_token(token, cutoff=0.72)
        token = SYNONYMS.get(token, token)
        corrected.append(token)
    return corrected, " ".join(corrected)</div>

    <h2 class="subsection-title">6.3 Intent Routing &amp; Response Formation Engine</h2>
    <p>
        Intent classification evaluates token set intersections. When comparative keywords accompany two recognized colleges, the system dynamically constructs an HTML comparison matrix.
    </p>

    <div class="code-snippet">def handle_comparison(colleges):
    \"\"\"Generates a structured side-by-side comparison table.\"\"\"
    c1, c2 = colleges[0], colleges[1]
    return f'''&lt;div class="comparison-card"&gt;
        &lt;h4&gt;College Comparison: {c1['name']} vs {c2['name']}&lt;/h4&gt;
        &lt;table class="comp-table"&gt;
            &lt;tr&gt;&lt;th&gt;Attribute&lt;/th&gt;&lt;th&gt;{c1['name']}&lt;/th&gt;&lt;th&gt;{c2['name']}&lt;/th&gt;&lt;/tr&gt;
            &lt;tr&gt;&lt;td&gt;Location&lt;/td&gt;&lt;td&gt;{c1['location']}&lt;/td&gt;&lt;td&gt;{c2['location']}&lt;/td&gt;&lt;/tr&gt;
            &lt;tr&gt;&lt;td&gt;Entrance Exam&lt;/td&gt;&lt;td&gt;{c1['exam']}&lt;/td&gt;&lt;td&gt;{c2['exam']}&lt;/td&gt;&lt;/tr&gt;
            &lt;tr&gt;&lt;td&gt;Annual Fees&lt;/td&gt;&lt;td&gt;{c1['fees']}&lt;/td&gt;&lt;td&gt;{c2['fees']}&lt;/td&gt;&lt;/tr&gt;
            &lt;tr&gt;&lt;td&gt;KEA Code&lt;/td&gt;&lt;td&gt;{c1.get('kea_code', 'N/A')}&lt;/td&gt;&lt;td&gt;{c2.get('kea_code', 'N/A')}&lt;/td&gt;&lt;/tr&gt;
        &lt;/table&gt;
    &lt;/div&gt;'''</div>

    <h2 class="subsection-title">6.4 Flask Web Server &amp; RESTful API (app.py)</h2>
    <p>
        The HTTP interface is implemented in <code>app.py</code> as a RESTful endpoint handling incoming POST requests with error recovery.
    </p>

    <div class="code-snippet">@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    \"\"\"Receives user message payload, queries engine, and returns response.\"\"\"
    data = request.get_json(silent=True)
    if not data or 'message' not in data:
        return jsonify({'error': 'Invalid request payload', 'success': False}), 400
    user_msg = data.get('message', '').strip()
    if not user_msg:
        return jsonify({'reply': 'Please type a question to begin.', 'success': True}), 200
    reply, suggestions = chatbot.get_response(user_msg)
    return jsonify({'reply': reply, 'suggestions': suggestions, 'success': True})</div>

    <h2 class="subsection-title">6.5 Responsive Frontend Controller &amp; Dual Theming</h2>
    <p>
        The client JavaScript manages message dispatch, clipboard execution with visual confirmation, and smooth theme transitions:
    </p>

    <div class="code-snippet">async function sendMessage(text) {
    const message = text || chatInput.value.trim();
    if (!message || isWaiting) return;
    renderUserMessage(message);
    chatInput.value = '';
    setLoadingState(true);
    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        const data = await res.json();
        renderBotMessage(data.reply);
        renderSuggestions(data.suggestions);
    } catch (err) {
        renderBotMessage('Network connection error. Please try again.');
    } finally {
        setLoadingState(false);
    }
}</div>

    <!-- ═══════════════════════════════════════════════════════════════════════
         7. OUTPUT VERIFICATION AND PROJECT SCREENSHOTS
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">7. Output Verification and Project Screenshots</h1>

    <p>
        This section documents genuine, unedited output screenshots captured from the running CampusDesk AI application across all major query categories. Each figure is cleanly aligned and constrained within page boundaries.
    </p>

    <!-- Figures 7.1 & 7.2 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_01__" alt="Welcome Screen Dark Mode">
        <div class="figure-caption">Figure 7.1: Welcome Interface &amp; Initial Greeting in Dark Theme</div>
        <div class="figure-desc">
            The initial user interface in dark mode featuring the brand avatar, online status indicator, quick-topic suggestion pills (About NITK, Colleges in Karnataka, KCET Admission, RVCE Fees), and the bottom message input capsule.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_02__" alt="Welcome Screen Light Mode">
        <div class="figure-caption">Figure 7.2: Welcome Interface &amp; Initial Greeting in Light Theme</div>
        <div class="figure-desc">
            The initial user interface rendered in light mode. Demonstrates dynamic CSS variable re-binding with clean white cards, high-contrast typography, and persisting theme selection.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.3 & 7.4 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_03__" alt="NITK Surathkal Overview">
        <div class="figure-caption">Figure 7.3: Institutional Overview Query — "Tell me about NITK Surathkal"</div>
        <div class="figure-desc">
            Chatbot output displaying the comprehensive institution profile for NITK Surathkal, detailing campus location, NIRF engineering ranking, entrance examination channel (JEE Main), official web portal, and B.Tech branch offerings.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_04__" alt="IIT Bombay Fees">
        <div class="figure-caption">Figure 7.4: Tuition &amp; Fee Structure Query — "What are the fees at IIT Bombay?"</div>
        <div class="figure-desc">
            Detailed tuition breakdown for IIT Bombay illustrating per-semester tuition fees, hostel/mess charges, one-time security deposits, and government 100% tuition remission policies for SC/ST/PwD candidates.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.5 & 7.6 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_05__" alt="IIT Madras Courses">
        <div class="figure-caption">Figure 7.5: Branch Offerings Query — "What BTech courses does IIT Madras offer?"</div>
        <div class="figure-desc">
            Listing of undergraduate engineering branches available at IIT Madras, including Computer Science, Electrical, Mechanical, Aerospace, Chemical, and Data Science specializations.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_06__" alt="KCET Admission Procedure">
        <div class="figure-caption">Figure 7.6: State Counseling Workflow — "How does the KCET admission process work?"</div>
        <div class="figure-desc">
            Step-by-step guidance explaining the Karnataka Examination Authority (KEA) admission lifecycle: CET examination, verification slip issuance, option entry choice filling, mock allotment, and college reporting.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.7 & 7.8 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_07__" alt="NITK vs RVCE Comparison">
        <div class="figure-caption">Figure 7.7: Comparative Evaluation — "Compare NITK and RVCE"</div>
        <div class="figure-desc">
            A structured side-by-side comparative table evaluating National Institute of Technology Karnataka (NITK) against RV College of Engineering across location, tier, admission exam, annual fees, and average placement packages.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_08__" alt="KEA Code Lookup">
        <div class="figure-caption">Figure 7.8: Official KEA Code Lookup — "KCET code for RVCE"</div>
        <div class="figure-desc">
            Instantaneous retrieval of the official Karnataka Examination Authority Option Entry code (E005) for RV College of Engineering, presented in an easy-to-read monospace badge to eliminate choice-filling errors.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.9 & 7.10 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_09__" alt="JoSAA Quota Policy">
        <div class="figure-caption">Figure 7.9: Domicile Quota Guidance — "nit surathkal home state quota"</div>
        <div class="figure-desc">
            In-depth explanation of the 50% Home State (HS) versus 50% Other State (OS) seat reservation model implemented at NITK Surathkal under centralized JoSAA counseling guidelines.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_10__" alt="Mangalore Regional Colleges">
        <div class="figure-caption">Figure 7.10: Regional Institution Filter — "Engineering colleges in Mangalore"</div>
        <div class="figure-desc">
            Geographic institution filter listing Coastal Karnataka / Mangaluru engineering colleges along with their respective KEA codes (NITK, MITE Moodabidri, NMAMIT Nitte, Sahyadri, SJEC Vamanjoor, Canara).
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.11 & 7.12 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_11__" alt="Verification Documents Checklist">
        <div class="figure-caption">Figure 7.11: Verification Checklist — "What documents are required for admission?"</div>
        <div class="figure-desc">
            Mandatory certificate checklist required for physical and online document verification under KEA and JoSAA (Marks Cards, Study Certificates, Caste/Income Certificates, Rural/Kannada Medium certificates).
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_12__" alt="Engineering Eligibility Criteria">
        <div class="figure-caption">Figure 7.12: Academic Eligibility Standards — "What is the eligibility criteria for engineering?"</div>
        <div class="figure-desc">
            Detailed breakdown of eligibility thresholds: 45% aggregate in Physics, Chemistry, and Mathematics (40% for reserved categories) for Karnataka state seats, and 75% in 12th standard for IITs/NITs.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.13 & 7.14 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_13__" alt="College & Class Timings">
        <div class="figure-caption">Figure 7.13: College Timings Query — "What are the class timings?"</div>
        <div class="figure-desc">
            Explanation of academic working schedules: standard lecture hours (typically 9:00 AM to 5:00 PM), practical laboratory blocks, lunch breaks, and Saturday schedule guidelines across engineering institutions.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_14__" alt="Fuzzy Spell Correction">
        <div class="figure-caption">Figure 7.14: Typo Tolerance — "feez of mite colledge"</div>
        <div class="figure-desc">
            Demonstration of standard library difflib fuzzy spell correction handling misspelled inputs ("feez" &rarr; "fees", "colledge" &rarr; "college") and successfully returning the accurate fee structure for MITE Moodabidri.
        </div>
    </div>

    <div class="page-break"></div>

    <!-- Figures 7.15 & 7.16 -->
    <div class="figure-container">
        <img class="figure-image" src="__IMG_15__" alt="MITE Moodabidri Overview Light Mode">
        <div class="figure-caption">Figure 7.15: Light Mode College Profile — "Tell me about MITE college"</div>
        <div class="figure-desc">
            Complete institutional overview of Mangalore Institute of Technology and Engineering (MITE Moodabidri, KEA Code E142) rendered in light mode, highlighting autonomous VTU status, campus facilities, and placement statistics.
        </div>
    </div>

    <div class="figure-container">
        <img class="figure-image" src="__IMG_16__" alt="IIT Bombay vs NIT Trichy">
        <div class="figure-caption">Figure 7.16: National Institute Comparison — "Compare IIT Bombay and NIT Trichy"</div>
        <div class="figure-desc">
            Side-by-side comparison table evaluating India's top IIT (IIT Bombay) against India's top NIT (NIT Trichy), illustrating admission channel differences (JEE Advanced vs JEE Main) and distinct fee scales.
        </div>
    </div>

    <!-- ═══════════════════════════════════════════════════════════════════════
         8. CONCLUSION AND FUTURE SCOPE
    ═══════════════════════════════════════════════════════════════════════ -->
    <div class="page-break"></div>
    <h1 class="section-title">8. Conclusion and Future Scope</h1>

    <h2 class="subsection-title">8.1 Project Summary &amp; Objective Fulfillment</h2>
    <p>
        <strong>CampusDesk AI</strong> successfully demonstrates the viability and superiority of a domain-specialized, rule-and-fuzzy-matching advisory chatbot for engineering admissions. By rejecting bloated third-party commercial language models, the project fulfills all primary objectives: delivering factual, sub-15ms query resolution, zero recurring operational expense, 100% offline reliability, and robust tolerance against student spelling errors.
    </p>

    <h2 class="subsection-title">8.2 Actual Implementation Results</h2>
    <p>
        The completed application incorporates verified institutional records across all 23 IITs, all 31 NITs, and over 40 top Karnataka engineering colleges. The system achieved a 100% passing rate across six automated verification test suites covering synonym variations, word permutations, fuzzy spelling corrections, KEA code retrievals, and comparison matrix generation.
    </p>

    <h2 class="subsection-title">8.3 Known System Limitations &amp; Future Scope</h2>
    <p>
        While highly effective within its target domain, CampusDesk AI has specific boundaries and clear upgrade avenues:
    </p>
    <ul>
        <li><strong>Static Annual Cutoff Data:</strong> Counseling cutoffs fluctuate between active rounds; the system currently presents historical closing rank ranges rather than dynamic intra-round seat matrices.</li>
        <li><strong>Unindexed Private Colleges:</strong> The knowledge base prioritizes accredited, premier national and state colleges; unaccredited tier-3 private institutions outside Karnataka are not currently indexed.</li>
        <li><strong>Multilingual Natural Language Support:</strong> Implementing phonetic transliteration models to process queries written in regional Indian scripts, particularly Kannada and Devanagari Hindi.</li>
        <li><strong>Automated Official Web Scraping:</strong> Establishing scheduled background scraping tasks to parse newly released KEA and JoSAA PDF gazettes as soon as counseling notifications are published.</li>
        <li><strong>WhatsApp &amp; Telegram Webhook Integration:</strong> Exposing the Flask REST endpoint to messaging platform webhooks to provide accessible counseling assistance directly over mobile messaging apps.</li>
    </ul>

</body>
</html>
"""

    html = html.replace("__DIAGRAM__", svg_diagram)
    for placeholder, b64_img in img_map.items():
        html = html.replace(placeholder, b64_img)

    with open(HTML_OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated HTML documentation: {HTML_OUTPUT_PATH} ({len(html):,} bytes)")
    return HTML_OUTPUT_PATH

def convert_html_to_pdf(html_path, pdf_path):
    print(f"Converting HTML to PDF via {os.path.basename(EDGE_PATH)}...")
    cmd = [
        EDGE_PATH,
        "--headless",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        "--enable-blink-features=PagedMediaPageMarginBoxes",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{html_path.replace(os.sep, '/')}"
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(2)
    if os.path.exists(pdf_path):
        size = os.path.getsize(pdf_path)
        print(f"SUCCESS: PDF generated at: {pdf_path} ({size:,} bytes)")
        return True
    else:
        print(f"ERROR: Failed to generate PDF. Return code: {res.returncode}")
        print(res.stderr.decode("utf-8", errors="ignore"))
        return False

def main():
    html_path = generate_documentation_html()
    convert_html_to_pdf(html_path, PDF_OUTPUT_PATH)

if __name__ == "__main__":
    main()
