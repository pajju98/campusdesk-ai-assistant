"""
app.py - Flask Backend for Student Query Chatbot
=================================================
This file:
  1. Creates a Flask web application.
  2. Serves the chatbot web page (index.html) at the root URL "/".
  3. Provides an API endpoint "/chat" that:
       - Receives the user's message as JSON.
       - Calls get_response() from chatbot.py.
       - Returns the chatbot's answer as JSON, including contextual
         follow-up suggestion chips in a "suggestions" array.
"""

import os
import sys
from flask import Flask, render_template, request, jsonify

_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(_BACKEND_DIR)
_FRONTEND_DIR = os.path.join(_PROJECT_ROOT, "frontend")

if _BACKEND_DIR not in sys.path:
    sys.path.insert(0, _BACKEND_DIR)

from chatbot import get_response  # Import our chatbot brain

# ─────────────────────────────────────────────────────────────────────────────
# Create the Flask application
# ─────────────────────────────────────────────────────────────────────────────
app = Flask(
    __name__,
    template_folder=os.path.join(_FRONTEND_DIR, "templates"),
    static_folder=os.path.join(_FRONTEND_DIR, "static"),
)


# ─────────────────────────────────────────────────────────────────────────────
# ROUTE 1: Home Page
# URL: http://127.0.0.1:5000/
# ─────────────────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    """Serves the main chatbot web page (templates/index.html)."""
    return render_template("index.html")


# ─────────────────────────────────────────────────────────────────────────────
# HELPER: Build contextual follow-up suggestion chips
# ─────────────────────────────────────────────────────────────────────────────
def _build_suggestions(user_message):
    """
    Returns a list of 4-6 contextual follow-up chip labels based on
    what the user just asked about, so the frontend chip strip stays
    relevant after every reply.
    """
    msg = user_message.lower()

    # College-specific contextual chips
    college_chip_map = [
        (("rvce", "r.v."),
         ["RVCE fees", "RVCE courses", "KCET code for RVCE", "RVCE hostel", "RVCE placements"]),
        (("bmsce", "bms college"),
         ["BMSCE fees", "BMSCE courses", "KCET code of BMSCE", "BMSCE hostel", "Compare RVCE and BMSCE"]),
        (("msrit", "ramaiah"),
         ["MSRIT fees", "MSRIT courses", "KEA code for MSRIT", "MSRIT hostel", "Compare MSRIT and RVCE"]),
        (("mite", "moodabidri"),
         ["MITE fees", "MITE courses", "KEA code for MITE", "MITE hostel", "Compare MITE and Sahyadri"]),
        (("nitk", "surathkal"),
         ["NITK fees", "NITK courses", "NITK home state quota", "NITK placements", "Compare NITK and RVCE"]),
        (("iit bombay", "iitb"),
         ["IIT Bombay fees", "IIT Bombay courses", "IIT Bombay placements", "Compare IIT Bombay and IIT Delhi"]),
        (("iit madras", "iitm"),
         ["IIT Madras fees", "IIT Madras courses", "IIT Madras placements", "Compare IIT Madras and IIT Bombay"]),
        (("iit delhi", "iitd"),
         ["IIT Delhi fees", "IIT Delhi courses", "IIT Delhi hostel", "Compare IIT Delhi and IIT Bombay"]),
        (("iit kanpur", "iitk"),
         ["IIT Kanpur fees", "IIT Kanpur courses", "IIT Kanpur placements", "Compare IIT Kanpur and IIT Delhi"]),
        (("iit roorkee",),
         ["IIT Roorkee fees", "IIT Roorkee courses", "IIT Roorkee placements", "Compare IIT Roorkee and IIT Delhi"]),
        (("nit trichy", "nitt"),
         ["NIT Trichy fees", "NIT Trichy courses", "NIT Trichy home state quota", "Compare NIT Trichy and NITK"]),
        (("nit warangal", "nitw"),
         ["NIT Warangal fees", "NIT Warangal courses", "NIT Warangal quota", "Compare NIT Warangal and NITK"]),
        (("manipal", "mit manipal"),
         ["Manipal fees", "Manipal courses", "Manipal hostel", "Compare Manipal and VIT"]),
        (("vit", "vellore"),
         ["VIT fees", "VIT courses", "VIT placements", "Compare VIT and Manipal"]),
        (("iisc",),
         ["IISc courses", "IISc admissions", "IISc research programs", "Compare IISc and IIT Bombay"]),
        (("sahyadri",),
         ["Sahyadri fees", "Sahyadri courses", "Sahyadri hostel", "Compare Sahyadri and MITE"]),
        (("pesu", "pes university"),
         ["PESU fees", "PESU courses", "KCET code for PESU", "Compare PESU and RVCE"]),
    ]
    for keywords, chips in college_chip_map:
        if any(k in msg for k in keywords):
            return chips[:5]

    # Topic-based contextual chips
    if any(w in msg for w in ["fee", "fees", "cost", "tuition", "charges"]):
        return ["Fees at RVCE", "Fees at NITK", "Fees at IIT Bombay",
                "Fees at NIT Trichy", "KCET vs COMEDK fees difference"]

    if any(w in msg for w in ["course", "courses", "branch", "branches", "btech", "department"]):
        return ["Courses at IIT Madras", "Courses at NITK", "Courses at RVCE",
                "Top CSE colleges in Karnataka", "List all IITs"]

    if any(w in msg for w in ["admission", "admissions", "process", "apply", "procedure"]):
        return ["KCET admission process", "JoSAA counselling steps",
                "COMEDK admission", "Documents required for admission",
                "Eligibility for IIT"]

    if any(w in msg for w in ["eligib", "eligible", "marks", "percentage", "cutoff"]):
        return ["Eligibility for IIT", "Eligibility for NIT", "Eligibility for KCET",
                "COMEDK cutoff", "JEE Advanced eligibility"]

    if any(w in msg for w in ["hostel", "accommodation", "residence", "dorm"]):
        return ["RVCE hostel", "NITK hostel", "IIT Delhi hostel",
                "Manipal hostel", "VIT hostel"]

    if any(w in msg for w in ["placement", "placements", "package", "salary", "lpa", "ctc"]):
        return ["IIT Madras placements", "NITK placements", "VIT placements",
                "RVCE placements", "Top placement colleges in India"]

    if any(w in msg for w in ["compare", "vs", "versus", "difference", "better"]):
        return ["Compare NITK and RVCE", "Compare IIT Bombay and NIT Trichy",
                "Compare VIT and Manipal", "Compare MITE and Sahyadri",
                "Compare IIT Madras and IIT Delhi"]

    if any(w in msg for w in ["list all iit", "all iit", "iits in india"]):
        return ["IIT Bombay overview", "IIT Madras overview", "IIT Delhi overview",
                "JEE Advanced eligibility", "Compare IIT Bombay and IIT Madras"]

    if any(w in msg for w in ["list all nit", "all nit", "nits in india"]):
        return ["NITK overview", "NIT Trichy overview", "NIT Warangal overview",
                "NIT home state quota", "Compare NITK and NIT Trichy"]

    if "iit" in msg:
        return ["List all IITs", "IIT Bombay fees", "IIT Madras courses",
                "JEE Advanced cutoff", "Compare IIT Bombay and IIT Delhi"]

    if "nit" in msg:
        return ["List all NITs", "NITK fees", "NIT Trichy courses",
                "NIT home state quota", "Compare NITK and NIT Trichy"]

    if any(w in msg for w in ["karnataka", "kcet", "kea", "comedk"]):
        return ["Colleges in Bengaluru under KCET", "Engineering colleges in Mangalore",
                "KCET admission process", "Compare RVCE and BMSCE",
                "KCET code for RVCE"]

    if any(w in msg for w in ["mangalore", "mangaluru", "udupi", "dakshina", "coastal"]):
        return ["Engineering colleges in Mangalore", "KEA code for MITE",
                "MITE fees", "Compare MITE and Sahyadri", "NMAMIT Nitte details"]

    if any(w in msg for w in ["bengaluru", "bangalore"]):
        return ["Colleges in Bangalore under KCET", "RVCE overview",
                "BMSCE overview", "MSRIT overview", "Compare RVCE and BMSCE"]

    if any(w in msg for w in ["mysuru", "mysore"]):
        return ["Colleges in Mysuru", "SJCE Mysuru details",
                "NIE Mysore details", "Compare SJCE and NIE", "Colleges in Karnataka"]

    if any(w in msg for w in ["hubli", "hubballi", "dharwad", "north karnataka"]):
        return ["Colleges in Hubli", "KLE Tech details", "BVB CET details",
                "Colleges in North Karnataka", "Colleges in Karnataka"]

    if any(w in msg for w in ["kcet code", "kea code"]):
        return ["KCET code for RVCE", "KEA code for MITE", "KCET code of BMSCE",
                "KEA code for MSRIT", "List colleges in Bengaluru"]

    if any(w in msg for w in ["quota", "home state", "josaa", "other state"]):
        return ["NITK home state quota", "How does home state quota work in NITs",
                "JoSAA counselling steps", "NIT Trichy quota",
                "Difference between HS and OS quota"]

    if any(w in msg for w in ["document", "documents", "required", "verification"]):
        return ["Documents for KCET verification", "Documents for JoSAA counselling",
                "Eligibility for NIT", "Eligibility for IIT", "KCET admission process"]

    if any(w in msg for w in ["scholarship", "financial", "aid", "fellowship"]):
        return ["NITK scholarships", "IIT Bombay scholarships",
                "KCET fee waiver", "SC/ST scholarship India", "Merit scholarships"]

    # Greeting and help - discovery chips
    return [
        "List all IITs", "List of NITs in India",
        "Colleges in Bengaluru under KCET", "Engineering colleges in Mangalore",
        "Compare NITK and RVCE"
    ]


# ─────────────────────────────────────────────────────────────────────────────
# ROUTE 2: Chat API Endpoint
# URL: http://127.0.0.1:5000/chat
# Method: POST
# ─────────────────────────────────────────────────────────────────────────────
@app.route("/chat", methods=["POST"])
@app.route("/api/chat", methods=["POST"])
def chat():
    """
    Receives a user message from the frontend (as JSON).
    Sends it to the chatbot, and returns the response (as JSON).

    Expected input JSON:  { "message": "What courses are available?" }
    Output JSON:          { "response": "...", "suggestions": ["chip1", ...] }
    """
    try:
        # Step 1: Read the JSON body from the frontend safely
        data = request.get_json(silent=True)

        # Step 2: Validate — make sure a JSON object (dict) was received
        if not isinstance(data, dict):
            return jsonify({
                "response": "⚠️ No data received or invalid format. Please send a message.",
                "suggestions": []
            }), 400

        # Step 3: Extract the "message" field
        user_message = data.get("message", "")

        # Step 4: Validate — make sure the message is not empty
        if not user_message or not user_message.strip():
            return jsonify({
                "response": "⚠️ Please type a question first! I'm here to help. 😊",
                "suggestions": []
            }), 400

        # Step 5: Get the chatbot's answer
        bot_reply = get_response(user_message)

        # Step 6: Build contextual follow-up suggestion chips
        suggestions = _build_suggestions(user_message)

        # Step 7: Return the answer as JSON
        return jsonify({"response": bot_reply, "suggestions": suggestions})

    except Exception as error:
        print(f"[ERROR] {error}")
        return jsonify({
            "response": "❌ Something went wrong on the server. Please try again.",
            "suggestions": []
        }), 500


# ─────────────────────────────────────────────────────────────────────────────
# Start the Flask development server
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  Student Query Chatbot — Starting Up!")
    print("  Open your browser and visit:")
    print("  http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True)
