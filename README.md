# Skill-Based Job Recommendation CLI

A modular Python command-line application that takes comma-separated user skills, normalizes input, evaluates match percentages across job roles, ranks roles from highest to lowest fit, shows matched and missing skills, and suggests the next skill to learn for the best-matched role.

## Features
- Case-insensitive skill input parsing and whitespace cleanup
- Match percentage calculation across multiple tech roles (AI/ML, Data, and Backend tracks)
- Descending role ranking (`sorted()`)
- Matched skills, missing skills, and next-skill recommendation for the top match

## How to Run
```bash
python app.py
