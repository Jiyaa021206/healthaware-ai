# HealthAware AI — Version 2.0

**Health Awareness and Education | SDG 3: Good Health and Well-being**

HealthAware AI is a student-oriented educational web application built with Python and Streamlit. It provides general learning content about prevention, hygiene, nutrition and everyday wellbeing.

> **Safety notice:** This is an educational prototype. It does not diagnose, triage, prescribe, calculate personal medical risk or replace a qualified healthcare professional. Do not use it for emergencies.

## Version 2.0 features
1. Overview dashboard with learning metrics and visual cards.
2. Doctor-themed FAQ assistant with conversation history.
3. Seven expanded Health Library topics.
4. Nutrition guide with 52 foods grouped by breakfast, lunch, snacks and dinner; approximate calories, protein, carbohydrates, fat, vitamins and serving sizes.
5. Twenty Myth vs Fact entries with explanations.
6. Eight quiz sets with ten questions each (80 total); +1 point for correct answers and retry feedback for incorrect answers.
7. Twenty rotating daily tips and an Asia/Kolkata clock.

## Technology
- Python 3.10+
- Streamlit
- scikit-learn (TF-IDF and cosine similarity)
- NumPy (dependency of scikit-learn)
- python-docx (for report generation; not needed to run the app)

## Run in PyCharm (Windows)
1. Extract `HealthAware_AI_V2.zip`.
2. Open the `HealthAware_AI_V2` folder in PyCharm.
3. Create/select a Python 3.10+ virtual environment.
4. Open the PyCharm Terminal at the project root.
5. Install packages:
   ```bash
   python -m pip install -r requirements.txt
   ```
   If `python` is not recognised, try `py -m pip install -r requirements.txt`.
6. Run:
   ```bash
   python -m streamlit run app.py
   ```
   Or:
   ```bash
   py -m streamlit run app.py
   ```
7. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Project structure
```text
HealthAware_AI_V2/
├── app.py
├── chatbot.py
├── content.py
├── requirements.txt
├── README.md
├── .gitignore
├── docs/
│   └── PROJECT_DOCUMENTATION.md
└── PROJECT_DOCUMENTATION.docx
```

## Chatbot method
The assistant is retrieval-based, not generative. It vectorises a fixed list of FAQ questions using `TfidfVectorizer`, compares the user's question using cosine similarity, and returns the closest prepared educational answer when similarity exceeds a conservative threshold. Otherwise it displays a safe fallback.

## Nutrition data
All food values are approximate estimates per displayed serving. Recipes, brands, ingredients, cooking methods and portion sizes can change the values. The guide is not a meal plan and does not provide personalised targets.

## Test checklist
- Open all seven navigation pages.
- Ask a supported question and an unrelated question in the chatbot.
- Check all seven library topics.
- Filter nutrition by each meal and search for a food.
- Expand several myths and confirm explanations appear.
- Complete one quiz set, test correct and incorrect answers, and retake.
- Check the Tip of the Day and confirm the clock uses India Standard Time.
- Resize the browser and check layout.

## GitHub publishing
1. Sign in to GitHub and choose **New repository**.
2. Name it `HealthAware-AI` (or another name you prefer).
3. Choose Public or Private according to your submission requirements.
4. Do not initialise with another README if you plan to upload this folder directly.
5. In PyCharm, open the Terminal at this folder and run:
   ```bash
   git init
   git add .
   git commit -m "HealthAware AI Version 2.0"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```
6. Replace the example remote with the repository URL shown by GitHub. Never publish private credentials or `.env` files.

## Suggested references
- United Nations SDG 3: https://sdgs.un.org/goals/goal3
- World Health Organization: https://www.who.int/health-topics
- WHO healthy diet: https://www.who.int/news-room/fact-sheets/detail/healthy-diet
- WHO physical activity: https://www.who.int/news-room/fact-sheets/detail/physical-activity
- WHO vaccines and immunization: https://www.who.int/health-topics/vaccines-and-immunization
- Streamlit documentation: https://docs.streamlit.io/
- scikit-learn TF-IDF: https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction

Before academic submission or public deployment, review health information against current official guidance and add institution-specific author details.
