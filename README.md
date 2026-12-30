# Career Explorer — dissertation prototype

Flask career exploration app for international university students. The chosen career field controls both the questions and the allowed recommendations.

## Run

```sh
python3 -m pip install -r requirements.txt
python3 app.py
```

Open http://127.0.0.1:5001. Debug mode is off by default. Restart after Python changes.

## Field-specific behaviour

Choose an education level and a **career field to explore**. The field may differ from the student's academic subject. The internal form name `subject` is retained for compatibility; it now means the intended career field, not academic qualifications.

`field_catalogue.py` defines an explicit allowlist of career titles for each field. This is a hard boundary applied on the server before scoring; subject similarity, high unrelated skill ratings or a modified form cannot expand it. Technical skills, transferable skills and interests are derived from exactly those careers. There is no “show all fields” override.

- Fashion: Fashion Design Assistant, Pattern Cutting Assistant, Fashion Visual Merchandising Assistant. Questions include textiles, garment construction, sketching and relevant design/transferable skills. No programming.
- Education: Education Programme Assistant and Teaching Assistant. Questions include learning activities, inclusive support, communication and teamwork. No Data Analyst, Software Developer or generic project roles.
- Engineering: Engineering Project Assistant and Engineering Design Assistant. Questions include CAD, testing, planning and problem solving. No generic software careers.

The catalogue contains 21 illustrative roles. Coverage is limited. Architecture and Other/interdisciplinary have no dedicated profiles yet and produce an explicit unsupported-field message rather than unrelated results. Other fields have only the explicitly listed profiles; no catalogue claims to cover the whole industry.

Changing the field updates all three sections in the browser while retaining choices within the current form. The server validates only the active field questions and ignores unrelated answers. Without JavaScript, choose a field and use **Update field questions**. Editing retains submitted active-field answers without database storage. Comparison accepts only displayed careers from that same field.

## Matching and limitations

Each rating is 0–5, or **Not sure / not assessed**. Blank is incomplete; not-assessed is missing, not zero. Only roles with all their listed fields assessed, some skill evidence and some relevant interest are ranked. Up to five results are shown, including fewer or none.

Base score = 70% average skill alignment + 30% interest alignment. Skill alignment is rating / illustrative target, capped at 1. Final score = base × (0.5 + 0.5 × weakest skill alignment). Zero experience can therefore appear as a development gap and halves the base score; it does not bar a future learning route. Gaps are explicit and roles below a target are labelled as development options. Education informs entry-route guidance, not capability scores. Field membership has no score bonus. Ties follow catalogue order.

All numerical targets, weights, questionnaire wording and field membership are authored prototype assumptions. There is no imported occupational database or trained ML model. Scores are neither employability probabilities nor validated assessments. Selecting a field does not establish qualifications, suitability, safeguarding clearance, work authorisation or professional registration. Official profile links provide occupational context and current entry-route information, not validation of the app's score or assistant-role adaptations.

## Sources, privacy and standards

The source notes reference O*NET for selected occupational context; the results link to the UK National Careers Service for selected Fashion, Education and Engineering profiles. See `questionnaire_data.py`, `field_catalogue.py` and the review notes in `docs/dissertation-plan.md`. Sources were consulted on 5 December 2026. No source endorses the prototype. Review occupational data licensing before any future import; no imported O*NET numeric scales are used here.

No accounts, database, analytics, profile logging or localStorage are added. Submitted profiles travel in POST requests and hidden form fields; POST responses use `Cache-Control: no-store`. Browser history, university study records, reverse-proxy logs and deployment configuration need separate review. Do not collect participant research data before required university ethical approval and informed consent.

Accessibility measures include labelled controls, keyboard navigation, visible focus, native-select fallback, status announcements and a no-JavaScript update flow. WCAG 2.2 AA is a review target, not a certified conformance claim. UK data-protection guidance informs minimisation and privacy design; legal compliance depends on the actual deployment, controller, lawful basis, notices, retention and handling practices. This repository is not a compliance certification.

## Files and checks

- `model.py`: questionnaire definitions, field-limited scoring and explanations.
- `field_catalogue.py`: all career profiles, allowed careers per field and official reference links.
- `questionnaire_data.py`: domain questions, examples and context sources.
- `app.py`: validation, edit/comparison routes and response headers.
- `templates/`, `static/`: form, results, dropdowns and dynamic question filtering.
- `docs/dissertation-plan.md`: study planning, source register and validation limitations.

Run `python3 -m unittest discover -s tests -v`. Checks cover strict field boundaries, all field question sets, tampered submissions, missing/unknown answers, score behaviour and comparison isolation. They establish software behaviour, not occupational accuracy or psychometric reliability. Browser, keyboard and screen-reader checks remain necessary before participant deployment.

## Development Environment

- Python: 3.14.3
- Flask: 3.1.3
- Development editor: Visual Studio Code
- Testing framework: Python unittest

## Online Application

https://career-explore-2-0.onrender.com

## Automated Testing

Run the automated test suite using:

    python3 -m unittest discover -s tests -v

The original test suite contained 13 functional tests.
Three additional regression tests were introduced to
verify recommendation scoring consistency.

The updated local test suite contains 16 tests.