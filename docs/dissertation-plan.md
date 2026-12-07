# Career Explorer: system design and implementation notes

This document describes the current application, its design decisions, information sources and limitations. It supports the dissertation's requirements, design and implementation chapters.

## Project purpose

Career Explorer helps international university students explore career possibilities within a chosen field. It connects self-reported skills and interests with example career profiles and explains the resulting rankings.

The application is a Flask-based decision-support prototype. It uses transparent rules rather than a trained machine-learning model. Recommendations support exploration and discussion with a university careers adviser; they do not predict employment or establish professional eligibility.

## System inputs and outputs

| Inputs | Purpose |
| --- | --- |
| Education level | Personalises entry-route guidance without changing the matching score |
| Career field | Restricts both the questionnaire and the eligible career catalogue |
| Technical skills and proficiency | Describes experience with tasks relevant to the selected field |
| Transferable skills and proficiency | Describes relevant capabilities such as communication, teamwork and organisation |
| Career interests | Describes enjoyment of activities, independently of skill proficiency |

The results provide up to five ranked career options, match scores, personalised explanations, skill and interest analyses, basic skill gaps, suggested development activities and career information. Fewer than five options, including none, are allowed when the catalogue or assessed profile does not support more results.

## Data preparation and representation

### How the data was added

The current version uses a small, manually authored knowledge base stored in Python files. Career profiles and question examples were prepared with AI coding assistance, with selected occupational references used for context. There was no automated extraction, external dataset import, participant-data collection or model-training stage.

The preparation process was:

1. Define the supported career fields and select illustrative career titles for each field.
2. Write a short description and suggested learning activity for each role.
3. Assign the role a set of skill identifiers, example proficiency targets and relevant interest identifiers.
4. Define questionnaire labels, categories and proficiency examples using those same identifiers.
5. Connect each field to its allowed career titles explicitly.
6. Attach official occupational reference links where available, keeping their limitations separate from the authored numerical targets.
7. Check that referenced careers and question identifiers exist and that field-specific questions match the selected catalogue.

These steps describe construction of the prototype's knowledge base, not validation of industry requirements. All targets, weights and field assignments still need independent review.

### Career-profile structure

`CAREERS` in `field_catalogue.py` is a list of dictionaries. Each dictionary stores:

| Property | Representation | Use |
| --- | --- | --- |
| `career` | Career title string | Identifies the role in results and field mappings |
| `industry` | Industry description string | Provides context in results |
| `description` | Short text | Explains the role's purpose |
| `skills` | Dictionary of skill identifiers and positive example targets | Supports skill comparison and gap calculation |
| `interests` | List of interest identifiers | Selects the interests used for that role |
| `activity` | Short text | Suggests an example development activity |

For example, the current Teaching Assistant profile includes:

```python
{
    "career": "Teaching Assistant",
    "industry": "Education",
    "skills": {
        "lesson_planning": 3,
        "inclusive_learning": 3,
        "communication": 4,
        "teamwork": 4,
        "organisation": 3,
    },
    "interests": ["int_teaching", "int_people"],
    # The full record also includes a description and suggested activity.
}
```

These targets are example values on the app's self-rating scale. They are not employer requirements or numeric levels imported from an occupational source.

### Field mappings and questionnaire identifiers

`FIELD_CAREERS` in `field_catalogue.py` maps each field to a list of allowed career titles. For example:

```python
"Education": ["Education Programme Assistant", "Teaching Assistant"]
```

This explicit mapping controls eligibility; the `industry` display text does not perform the filtering. Career titles therefore need to remain unique and consistent with the mapping. `ROLE_REFERENCES` separately maps selected career titles to official source labels and URLs.

`FEATURES` in `model.py` uses tuples in the form `(identifier, label, category)`. Categories are Technical skills, Transferable skills and Career interests. Domain questions from `questionnaire_data.py` are added through `EXTRA_FEATURES`. The app uses:

- `KEYS` for recognised response identifiers.
- `LABELS` to turn identifiers into readable explanation text.
- `SKILL_GUIDES` and `EXTRA_GUIDES` for rating examples and development activities.

A shared identifier such as `lesson_planning` connects the questionnaire input, career target and explanation. Adding a new career or question requires updating these relationships consistently. The field dropdown is derived from the keys of `FIELD_CAREERS`.

### How user responses are handled

The form submits its active-field answers to Flask using POST. `app.py` validates the education level, field and displayed ratings. Numeric responses become integers; the `unknown` response becomes Python `None`. A missing or blank required answer is invalid. Questions outside the selected field are represented as `None` and do not influence ranking, even if extra values are submitted manually.

The response dictionary is passed to `CareerModel.recommend()`. It is processed for that request and is not written to a database or training file. Submitted active-field answers are carried in hidden form fields for editing and comparison, so they remain available in the current page flow without creating a saved user profile.

## User journey

1. Choose an education level and a career field to explore.
2. Complete the technical skills, transferable skills and interest questions displayed for that field.
3. Submit the profile and review ranked options and explanations.
4. Expand skill-gap information and suggested development activities.
5. Compare two or three options when enough results are available.
6. Edit retained answers to explore how different ratings affect the results, or start a new profile.

The career field may differ from the student's academic subject. The internal form key `subject` is retained for compatibility but represents the selected career field.

## Dynamic field-specific questions

A single explicit field-to-career mapping controls both questionnaire content and recommendation eligibility. The questions shown in all three sections are the union of the skills and interests used by the careers allowed in that field.

| Field | Example questions | Available career profiles |
| --- | --- | --- |
| Fashion and textiles | Fashion sketching, textile selection, pattern cutting, creativity and fashion interests | Fashion Design Assistant; Pattern Cutting Assistant; Fashion Visual Merchandising Assistant |
| Education | Lesson planning, inclusive learning support, communication, teamwork and teaching interests | Education Programme Assistant; Teaching Assistant |
| Engineering | CAD, testing and measurement, planning tools, problem solving and engineering interests | Engineering Project Assistant; Engineering Design Assistant |

Fashion and Education do not display programming questions. Education cannot return Data Analyst, Software Developer or unrelated project roles. The server enforces field membership before ranking, including when a submitted form contains unrelated answers.

Changing the field updates the questions automatically and preserves existing selections within the current form. Without JavaScript, a fallback button updates the questions through the server. Editing from results retains submitted active-field answers.

The catalogue currently contains 21 illustrative roles across 18 field options. Coverage varies by field. Architecture and built environment and Other/interdisciplinary have no dedicated profiles; the application shows a coverage message instead of substituting unrelated careers.

## Rating design and missing information

Skills use a self-reported proficiency scale:

| Rating | Meaning |
| --- | --- |
| 0 | No experience |
| 1 | Beginner |
| 2 | Basic |
| 3 | Intermediate |
| 4 | Advanced |
| 5 | Highly proficient |

Authored examples at levels 1, 3 and 5 help students interpret each skill. Experience may come from study, employment, volunteering or everyday activities.

Interests use a separate scale from no interest to very high interest. Enjoying an activity does not establish competence in it.

All rating dropdowns initially display “Select an option.” “Not sure / not assessed” is a valid response represented as missing information. It is distinct from a zero rating. Blank required answers are incomplete and rejected. A role is not scored when any of its listed skills or interests is unassessed.

## Rule-based decision logic

The system is a knowledge-based, rule-based recommender with weighted scoring. The knowledge base contains career profiles and field mappings; explicit rules determine which roles may be considered; the scoring algorithm orders the remaining roles. Despite the class name `CareerModel`, it is not a trained statistical model and does not learn from user submissions.

| Rule | Condition | Result |
| --- | --- | --- |
| Valid profile | Education level and field are recognised; displayed answers are valid | Continue; otherwise return a form error |
| Strict field membership | Career title appears in the selected field's allowlist | Consider the career; ignore careers outside that list |
| Complete assessment | Every skill and interest listed for that role has a numeric answer | Calculate the role's score; otherwise omit it |
| Some skill evidence | At least one skill listed for the role is above zero | Continue; otherwise omit the role |
| Some relevant interest | At least one listed interest is above zero | Continue; otherwise omit the role |
| Learning gap | A skill rating is below its example target | Record the gap and label the role as a development option |
| Score adjustment | A role has a low individual skill alignment | Reduce its weighted base score using the weakest-skill multiplier |
| Ranked output | One or more roles pass the rules | Sort by displayed score and return up to five |
| Limited coverage | No dedicated profiles exist for the selected field | Show a coverage message without substituting unrelated careers |
| Comparison boundary | Two or three distinct selected titles belong to the current displayed results | Show comparison; otherwise return an inline error |

A zero rating is assessed evidence of no experience; it is not the same as an unassessed response. The rules allow a role with an individual zero to remain an exploratory development option when other relevant skills and interests have positive ratings. These are prototype decision rules, not hiring criteria.

## Recommendation method

Only careers explicitly assigned to the chosen field are considered. A role also needs at least one listed skill above zero and at least one relevant interest above zero before it can receive a score.

For each listed skill:

```text
skill alignment = min(user proficiency / example role target, 1)
```

Average skill alignment and average relevant interest ratings are converted to percentages. The base score and final score are calculated as follows:

```text
base score = 0.70 × skill alignment percentage
           + 0.30 × interest alignment percentage

gap multiplier = 0.5 + 0.5 × lowest individual skill alignment

final match score = base score × gap multiplier
```

The weakest-skill adjustment reduces the influence of stronger ratings when another skill has a large gap. A zero in one skill halves the base score and remains visible as a learning gap; it does not automatically rule out a future career route. Education level provides guidance only. Field membership is a mandatory filter, not a score bonus. Equal scores follow catalogue order.

These weights, targets and rules are authored design assumptions. They are not validated occupational standards, job-readiness measures or probabilities of success.

### Algorithm steps and pseudocode

`field_careers()` retrieves only the profiles explicitly assigned to the chosen field. `subject_questions()` builds a union of their skill and interest identifiers, retaining the order used in `KEYS` for a consistent form layout. The same field boundary is used when scoring on the server.

```text
INPUT: validated ratings, education level, chosen career field
OUTPUT: at most five ranked career options with explanations

candidates = careers explicitly assigned to the chosen field
results = empty list

FOR each career in candidates:
    IF any listed skill or interest is unassessed:
        skip career
    IF no listed skill is above zero:
        skip career
    IF no listed interest is above zero:
        skip career

    alignments = min(rating / target, 1) for each listed skill
    skill_percentage = 100 × mean(alignments)
    interest_percentage = 100 × mean(listed interest ratings) / 5
    base = 0.70 × skill_percentage + 0.30 × interest_percentage
    multiplier = 0.5 + 0.5 × min(alignments)
    match = round(base × multiplier, 1)

    strengths = listed skills whose rating meets or exceeds the target
    gaps = listed skills whose rating is below the target
    order gaps by target minus rating, largest first
    record component scores, weakest skills, explanations and activities
    add career to results

sort results by rounded match score, highest first
retain catalogue order when displayed scores are equal
return the first five results, or all results if fewer than five exist
```

Intermediate calculations use full precision. Component scores are rounded for display; the final score is calculated from the unrounded values before being rounded to one decimal place. This means manually multiplying displayed rounded components may differ slightly from the final displayed score.

For a selected field with C candidate careers and at most Q listed skills and interests per career, scoring takes O(C × Q) work and sorting takes O(C log C). With the current small catalogue, processing does not require model training or a database query.

### Worked scoring example

Consider a hypothetical user exploring Education and the current Teaching Assistant profile:

| Skill | User rating | Example target | Alignment |
| --- | --- | --- | --- |
| Lesson planning | 2 | 3 | 2/3 |
| Inclusive learning support | 3 | 3 | 1 |
| Communication | 3 | 4 | 0.75 |
| Teamwork | 4 | 4 | 1 |
| Organisation | 3 | 3 | 1 |

Suppose teaching interest is 4/5 and supporting-people interest is 5/5. All listed fields are assessed, and the user has positive skill and interest evidence, so the role can be scored.

```text
Skill percentage = 100 × ((2/3 + 1 + 0.75 + 1 + 1) / 5)
                 ≈ 88.33%
Interest percentage = 100 × ((4 + 5) / 2) / 5 = 90%
Base score = 0.70 × 88.33... + 0.30 × 90 ≈ 88.83%
Lowest alignment = 2/3
Gap multiplier = 0.5 + 0.5 × (2/3) ≈ 0.8333
Final score = round(88.83... × 0.8333..., 1) = 74.0%
```

The explanation identifies lesson planning and communication as gaps of one rating point each. The role is labelled as a development option. The 74.0% figure expresses alignment with this example profile only; it is not a 74% chance of obtaining a job or evidence of qualification.

## Explanations and development activities

Each recommendation shows the skill and interest components, the weakest skill alignment and the gap multiplier used in its score. Skill tables compare the student's ratings with illustrative targets. Skills below their targets appear as gaps, and the role is labelled as a development option.

Suggested development plans prioritise up to three gaps and provide example activities, reflection and feedback prompts. They are learning suggestions, not accredited training plans or guarantees of qualification. Official career-profile links are supplied for selected roles so students can inspect current tasks and entry routes separately.

## Application structure

| File or directory | Responsibility |
| --- | --- |
| `app.py` | Flask routes, input validation, profile editing, comparison and response headers |
| `model.py` | Questionnaire definitions, field-specific question selection, scoring and explanation data |
| `field_catalogue.py` | All career profiles, field membership and official career references |
| `questionnaire_data.py` | Additional domain questions, proficiency examples and occupational context references |
| `templates/` | Profile form, results and shared page layout |
| `static/style.css` | Responsive layout, dropdown appearance and focus styles |
| `static/dropdowns.js` | Styled dropdown interaction with keyboard controls |
| `static/subject-questions.js` | Dynamic question visibility and active-field form requirements |
| `tests/test_matching.py` | Regression checks for matching, field boundaries and validation |

There is no database, user account system, imported occupational dataset or trained classifier. Flask is the application framework; Gunicorn is listed as an available server dependency.

## Information sources and provenance

The profiles and questionnaire were authored with AI coding assistance. Selected topics were informed by occupational references consulted on 5 December 2026. No source endorses the app or validates its scores.

| Reference | Contribution |
| --- | --- |
| [O*NET Content Model](https://www.onetcenter.org/content.html) | Context for distinguishing skills and knowledge from career interests |
| [O*NET Fashion Designers](https://www.onetonline.org/link/summary/27-1022.00) | Context for fashion concepts, fabrics and pattern-related tasks |
| [O*NET Mechanical Engineers](https://www.onetonline.org/link/summary/17-2141.00) | Context for technical design, testing and measurement |
| [National Careers Service: Fashion designer](https://nationalcareers.service.gov.uk/job-profiles/fashion-designer) | Fashion design responsibilities and entry-route context |
| [National Careers Service: Pattern cutter](https://nationalcareers.service.gov.uk/job-profiles/pattern-cutter) | Pattern preparation and garment-sample context |
| [National Careers Service: Visual merchandiser](https://nationalcareers.service.gov.uk/job-profiles/visual-merchandiser) | Display design and merchandising context |
| [National Careers Service: Teaching assistant](https://nationalcareers.service.gov.uk/job-profiles/teaching-assistant) | Classroom support, learning activities and entry-route context |
| [National Careers Service: Mechanical engineering technician](https://nationalcareers.service.gov.uk/job-profiles/mechanical-engineering-technician) | Engineering support and technical task context |

Question wording, examples, numerical targets, field mappings, assistant-role adaptations and scoring remain project-authored assumptions. O*NET describes US occupations; local requirements may differ. Official reference profiles are not necessarily identical to the assistant roles represented in the app. Source licensing and attribution need review before any future dataset import.

## Privacy, accessibility and responsible use

The app does not add accounts, analytics, profile persistence or localStorage. Profile information is transmitted through POST requests and hidden form fields. POST responses carry `Cache-Control: no-store`. Browser behaviour, hosting logs and any separately collected research records require their own data-handling arrangements.

Privacy design is informed by [ICO guidance on data protection by design and by default](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/guide-to-accountability-and-governance/data-protection-by-design-and-by-default/). Legal compliance depends on the actual deployment and institutional arrangements; it is not established by these implementation measures alone.

Accessibility measures include labels, keyboard controls, focus indicators, status messages, responsive layouts and native/no-JavaScript fallbacks. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) is an accessibility review target. Full browser, screen-reader and conformance testing has not been completed.

The system does not assess work authorisation, safeguarding clearance, professional registration or eligibility for regulated occupations. Students must check current employer, regulator and destination-country requirements separately. Any participant research remains subject to the university's required ethical approval and consent procedures.

## Verification and current limitations

The automated suite currently contains 13 regression tests covering strict field boundaries, dynamic-question mappings, invalid and modified submissions, unassessed answers, score behaviour, retained answers and career comparison. A cleanup comparison across 72 field/rating combinations confirmed unchanged rankings, scores and displayed gaps.

Run the checks with:

```sh
python3 -m unittest discover -s tests -v
```

Software tests establish implementation behaviour. They do not establish recommendation accuracy, questionnaire reliability or occupational competence.

Current limitations include the small authored catalogue, incomplete coverage of disciplines, subjective self-ratings, unvalidated targets and weights, and exclusion of roles that depend on unassessed answers. Independent professional review, documented occupational-data mapping and evidence of user understanding are needed before stronger claims can be made.

## Potential technical improvements

Future development could expand dedicated field catalogues, introduce versioned occupational data with documented mappings, improve entry-route information and evaluate sensitivity to alternative scoring choices. Any introduction of machine learning should be justified against the transparent rule-based baseline and supported by suitable data and validation evidence.
