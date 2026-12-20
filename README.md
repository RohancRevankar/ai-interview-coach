# AI Interview Coach

A live AI app that generates interview questions with sample answers for technical and non-technical roles.

## What it does
- Pick role type (technical or non-technical) and a job role from a dropdown
- Choose difficulty (easy, medium, hard) and experience level
- Choose how many questions you want (1 to 10)
- Builds a custom prompt and calls an LLM through the Groq API
- Shows questions with short sample answers

## Tech
Python, Streamlit, Groq API (GPT-OSS 120B)

## How to run
1. Get a free API key at https://console.groq.com
2. Run: py -m pip install -r requirements.txt
3. Set your key: setx GROQ_API_KEY "your_key" (then reopen the terminal)
4. Run: py -m streamlit run chat.py