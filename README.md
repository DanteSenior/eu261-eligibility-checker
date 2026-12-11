<img width="452" height="422" alt="UserPersona" src="https://github.com/user-attachments/assets/3de9a2a0-5e1d-4128-9824-f67b665d1381" />
# ✈️ EU261 Eligibility Checker

**Live app:** https://eu261-eligibility-checker.streamlit.app/

## Project Overview

Passengers who experience delays, cancellations or missed connections may be eligible for compensation under EU261 or UK261, the United Kingdom's version of EU261. This project will focus only on EU261 for phase 1; later phases may introduce UK261.

The issue is that passengers may not be aware of their eligibility and may apply for compensation when they are not eligible; this increases caseloads and handling costs for customer relations teams while delaying responses to passengers with valid claims.

An EU261 checker application will allow passengers to quickly see, for free, whether they are eligible for compensation, reducing ineligible claims, caseloads, and customer relations handling costs for the airline. Customers get a quick, clear answer without going through a claims management company.

## Design Process

### Ideation

<img width="857" height="355" alt="Ideation" src="https://github.com/user-attachments/assets/31590b95-65f7-4bcd-9627-fc7da990729c" />

### User Persona

<img width="452" height="422" alt="UserPersona" src="https://github.com/user-attachments/assets/0de4c554-3c87-46da-9d83-456315e67dd7" />

### Initial Sketch

<img width="4032" height="3024" alt="Whiteboard Drawing" src="https://github.com/user-attachments/assets/35f860d9-5f7f-4748-a664-7a4e0ba6d739" />

### Figma Prototype

<img width="769" height="476" alt="Hi-Fi Prototype " src="https://github.com/user-attachments/assets/63e61bcc-5af5-43b0-ad4d-21f8e7ef4709" />

## Requirements Specification

### Functional Requirements
- **FR1:** The user can state whether the airline is EU-based.
- **FR2:** The user can enter the arrival delay in hours.
- **FR3:** The app shows whether the user is eligible and, if not, why.
- **FR4:** The app shows the compensation amount based on flight distance.
- **FR5:** The app shows an error if both airports are the same.

### Non-Functional Requirements
- **NFR1:** A result is reached in five user inputs or fewer.
- **NFR2:** The result appears in under one second.
- **NFR3:** Mobile-usable UI

### Security Requirements
- **SR1:** No personal data stored
- **SR2:** No API keys in the repository
- **SR3:** App is available through Streamlit over HTTPS
- **SR4:** Inputs enforced via dropdowns

## User Documentation

Open the application via https://eu261-eligibility-checker.streamlit.app/. Then submit your arrival and departure airports, and select whether the airline is within the EU (e.g., Air France). Enter how late the flight arrived (in hours) and the reason the airline provided for the delay. Finally, tap **"Check eligibility"**, and the app will return an answer.

<img width="325" height="465" alt="Application" src="https://github.com/user-attachments/assets/6e83a333-efcd-4f9f-ab8b-9bf6c382b653" />

### Understand Your Results

- **Green ✅ Eligible:** shows the amount you are due: €250 up to 1,500 km, €400 for 1,500–3,500 km, €600 over 3,500 km.
- **Red ❌ Not eligible:** shows why you are not eligible for compensation, e.g., an extraordinary circumstance like severe weather.

> ⚠️ **Warning:** Note that UK departures aren't covered unless you fly into the EU on an EU airline; UK261 may apply instead. This is guidance only, and does not form legal advice.

## Technical Documentation

### Technologies
Python 3.12, Streamlit (UI), unittest (tests), GitHub Actions (CI), Streamlit Community Cloud (Hosting and CD).

### Project Repository Structure
```
eu261-eligibility-checker/
├── .github/workflows/tests.yml
├── data/
│   ├── airports.json
│   └── rules.json
├── docs/images/
├── tests/
│   ├── __init__.py
│   └── test_eligibility.py
├── app.py
├── eligibility.py
├── requirements.txt
└── README.md
```

### How to Run Locally
```bash
git clone https://github.com/DanteSenior/eu261-eligibility-checker.git
cd eu261-eligibility-checker
pip install -r requirements.txt
streamlit run app.py
```

The app will then open: http://localhost:8501.

First, run `python -m unittest -v` in the terminal to ensure the code runs in your local environment.

### CI/CD
- **CI:** GitHub Actions runs on every pull request and every push to main. A ruleset blocks merging unless the tests pass.
- **CD:** Streamlit Community Cloud redeploys automatically when main changes.

### How It Works
The `check()` function validates the input and checks the route scope, i.e. if it departs from the EU or arrives in the EU on an EU airline, then checks if the delay is at least 3 hours, while ruling out exempted causes of delay, e.g. air traffic control, then calculates the distance using the haversine formula (great circle distance) to pick one of three compensation bands using `rules.json`.

To edit the rules, edit `data/rules.json`; to expand the airport data, add a new line in `data/airports.json`.

## Evaluation

### What Worked Well
- Separating data (`rules.json`, `airports.json`), logic (`eligibility.py`), and the UI (`app.py`) kept files small and made the logic easy to test.
- Using test-driven development (TDD) defined what the code has to do.
- Scoping phase 1 allowed a small, quick MVP that could demonstrate the project's value.

### Challenges
- Styling Streamlit with custom CSS took significant time; some styles (e.g., full-width) did not apply as expected. AI could be used in the future to improve styling.
- Missing UK airports in the data file caused a `KeyError`, which unit tests caught.
- Post-Brexit rules complicate building this application because UK departures fall under UK261, not EU261.

### Improvements
- Add UK261, cancellations and denied boarding (phase 2).
- Look up flights by flight numbers, automatically giving the airports.
- Add more unit tests to cover all functional requirements.
- Prepare for reformed EU261 rules, which will apply from October 2027.
