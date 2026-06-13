================================================================
MEETMIND — AI MEETING NOTES SUMMARIZER
Namaah Pvt Ltd | AI Researcher & Innovation Lead Internship Assignment
Name - Krutika katke
================================================================

SUBMISSION OVERVIEW
-------------------
This submission presents MeetMind, a fully functional AI-powered
meeting notes summarizer built as a complete full-stack application.
The prototype is live and runnable locally using Python + Flask +
Google Gemini API (free tier).


FOLDER STRUCTURE
----------------
01_Assignment_Document/
   MeetMind_Assignment_Submission.docx
   → Full written submission covering all four sections:
     Section A: Research + Prototype Task
     Section B: AI Workflow Design
     Section C: Research + Tool Experimentation
     Section D: Idea to MVP + Process Documentation

02_Prototype_Code/
   meetmind/
   → Fully functional Flask backend + HTML frontend
   → See HOW TO RUN section below to launch locally

03_Screenshots/
   → Live screenshots of the working prototype
   → Covers all four output modes: Full Report, Quick Summary,
     Action Items, and Follow-up Email

04_Workflow_Diagram/
   → End-to-end system architecture and process flow diagram
   → Three-lane layout: Input → AI Processing → Output


HOW TO RUN THE PROTOTYPE
-------------------------
Requirements: Python 3.8+, internet connection, Gemini API key
(free at https://aistudio.google.com/app/apikey)

Step 1: Open Terminal and navigate to the prototype folder
        cd path/to/02_Prototype_Code/meetmind

Step 2: Install dependencies
        pip install -r requirements.txt

Step 3: Add your Gemini API key
        Open the .env file and replace the placeholder:
        GEMINI_API_KEY=your_key_here

Step 4: Start the server
        python server.py

Step 5: Open your browser and go to:
        http://localhost:5050

Step 6: Click "Load full sample transcript" then click
        "Summarize Meeting" to see it in action.


WHAT THE PROTOTYPE DOES
------------------------
- Accepts any meeting transcript as plain text input
- Offers four output modes:
    Full Report     → 5-section structured document
    Quick Summary   → 3-sentence TL;DR
    Action Items    → Numbered list with owner + deadline
    Follow-up Email → Ready-to-send professional email
- Displays transcript statistics (words, speakers, lines)
- One-click copy to clipboard
- API key is stored securely on the backend (.env file)
  and never exposed to the browser


TECHNOLOGY STACK
-----------------
Frontend  : HTML, CSS, JavaScript (no frameworks)
Backend   : Python 3, Flask, Flask-CORS
AI Engine : Google Gemini 1.5 Flash (free tier)
Key Mgmt  : python-dotenv (.env file, never committed)


MANDATORY PHRASES (as required by assignment brief)
----------------------------------------------------
✦ Human Creativity + Artificial Intelligence
✦ The Future is Multimodal
✦ AI-Native Innovation Starts Here
✦ Intelligent Systems. Real Impact.
✦ Create. Experiment. Evolve.
All five phrases are included in the Assignment Document.


CONTACT
-------
Submitted for: Namaah Pvt Ltd AI Innovation & Execution Internship
Date: June 2026

================================================================
