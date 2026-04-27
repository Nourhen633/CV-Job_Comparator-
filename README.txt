**CV–Job Comparator
A simple Python tool that compares a CV with a job description by extracting keywords and checking how well they match. It supports PDF, TXT, DOCX, and URL-based job descriptions.

**Features
- Reads files from:
  - Local PDF, TXT, DOCX
  - URLs (auto-download + read)
- Extracts predefined technical and soft-skill keywords
- Finds common keywords between CV and job description
- Calculates a match percentage
- Gives feedback on CV strength
- Handles invalid inputs and asks the user again

** How It Works
- The `Ressources` class loads and reads files depending on their type.
- The `Analyser` class extracts keywords and compares them.
- The `main.py` script asks the user for file paths or URLs, loads the files, and prints the result.