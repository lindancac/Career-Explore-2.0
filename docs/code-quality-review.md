# Career Explorer - Code Quality Review

## 1. Review of app.py

### Strengths

- Explicit Flask route definitions.
- Server-side validation of submitted profile values.
- HTTP 400 responses for invalid submissions.
- Request content size restrictions.
- Privacy-related HTTP response headers.
- Separation of recommendation logic from route handling.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Long import statement | Low |
| Long template argument lists | Low |
| Complex dictionary comprehension | Medium |
| Long validation error statement | Low |
| Complex comparison validation condition | Medium |
| Multiple responsibilities within recommend() | Medium |
| Limited function documentation | Low |

### Proposed Action

Improve formatting, readability and maintainability
while preserving existing routes, validation rules
and recommendation behaviour.

### Review Status

Initial source inspection completed.
No implementation changes have been applied.

## 2. Review of model.py

### Strengths

- Deterministic rule-based matching.
- Explicit career-field restrictions.
- Distinction between unknown and zero ratings.
- Transparent skill and interest alignment calculations.
- Explicit skill-gap adjustment.
- Ranked recommendations with explanatory information.
- Separation of education guidance from capability scoring.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Long comprehensions and calculations | Low |
| Embedded numerical scoring constants | Medium |
| Multiple responsibilities within recommend() | Medium |
| Large recommendation result dictionary | Medium |
| Imprecise internal readiness_factor naming | Medium |

### Behaviour to Preserve

- Skill alignment weighting: 70%.
- Interest alignment weighting: 30%.
- Existing skill-gap multiplier.
- Career-field eligibility boundaries.
- Treatment of unknown and zero ratings.
- Existing rounding and ranking behaviour.
- Recommendation explanations.

### Proposed Action

Improve readability through named constants, clearer
variable names and better separation of responsibilities
where justified.

Any changes to internal result keys must be coordinated
with dependent templates and tests.

### Review Status

Initial source inspection completed.
No implementation changes have been applied.

## 3. Review of the Career Knowledge Base

### Reviewed Files

- field_catalogue.py
- questionnaire_data.py

### Verified Knowledge Base Statistics

- Career profiles: 21
- Career fields: 18
- Supported career fields: 16
- Unsupported career fields: 2
- Questionnaire attributes: 39
- Careers with occupational reference entries: 7

### Data Integrity Checks

- Duplicate career titles: 0
- Duplicate questionnaire keys: 0
- Unknown career mappings: 0
- Unmapped career profiles: 0
- Invalid skill references or targets: 0
- Invalid interest references: 0
- Empty skill or interest requirements: 0

All seven internal consistency checks passed.

### Strengths

- Explicit career-field boundaries.
- Separation of career profiles and questionnaire data.
- Consistent references to questionnaire attributes.
- Structured representation of skills and interests.
- Explicit acknowledgement of authored profile assumptions.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Inconsistent dictionary indentation | Low |
| Long questionnaire tuples | Low |
| Positional tuple-based definitions | Medium |
| Limited occupational reference coverage | Medium |

### Proposed Action

Improve source code formatting and readability while
preserving career titles, field mappings, catalogue
ordering, questionnaire attributes and illustrative
skill targets.

### Limitations

Internal consistency does not establish occupational
validity or psychometric reliability.

Occupational source links and their current availability
were not independently verified during this review.

### Review Status

Initial source inspection and data integrity checks
completed. No implementation changes have been applied.

## 4. Review of HTML and Jinja Templates

### Reviewed Files

- templates/base.html
- templates/index.html
- templates/results.html

### Strengths

- Shared layout through Jinja template inheritance.
- Semantic HTML structure.
- Explicitly labelled questionnaire controls.
- Skip-to-content navigation.
- Accessible error and status roles.
- No-JavaScript questionnaire update mechanism.
- Transparent recommendation score explanations.
- Career comparison tables with captions and scoped headers.
- External links using noopener and noreferrer attributes.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Dense HTML formatting | Low |
| Long conditional template statements | Low |
| Complex nested Jinja expressions | Medium |
| Long recommendation explanation statements | Low |
| Hardcoded comparison route | Low |
| Further browser and accessibility verification | Medium |

### Proposed Action

Improve HTML indentation, template readability and
organisation while preserving existing form submission
behaviour, questionnaire values, recommendation
explanations and interface functionality.

### Limitations

Source inspection identifies accessibility-supporting
features but does not establish formal accessibility
conformance.

Rendered interfaces require further browser-based and
assistive-technology verification.

### Review Status

Initial source inspection completed.
No implementation changes have been applied.

## 5. Review of CSS and JavaScript

### Reviewed Files

- static/style.css
- static/dropdowns.js
- static/subject-questions.js

### JavaScript Syntax Verification

Both JavaScript files were checked using Node.js.

- Files checked: 2
- Syntax checks passed: 2
- Syntax errors detected: 0

### Strengths

- Responsive layout using CSS media queries.
- Reusable CSS colour variables.
- Visible keyboard focus indicators.
- Keyboard-operable custom dropdown controls.
- ARIA attributes supporting interface accessibility.
- Reduced-motion styling.
- Dynamic career-field questionnaire filtering.
- Disabled recommendation submission for unsupported fields.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Compact CSS formatting in repository snapshot | Low |
| CSS rule organisation | Low |
| Multiple responsibilities in dropdown initialisation | Medium |
| Complex conditional expressions | Medium |
| Further browser and keyboard verification | Medium |

### Proposed Action

Improve frontend source formatting, naming and
organisation while preserving the existing visual
design, questionnaire filtering and form submission
behaviour.

### Limitations

Successful JavaScript syntax checks do not establish
runtime correctness, browser compatibility or
formal accessibility conformance.

Further interaction and responsive layout testing
are required.

### Review Status

Initial source inspection and JavaScript syntax
verification completed.

No implementation changes have been applied.

## 6. Review of Automated Testing Code

### Reviewed File

- tests/test_matching.py

### Existing Test Results

- Total automated tests: 13
- Passed: 13
- Failed: 0
- Errors: 0
- Pass rate: 100%

### Strengths

- Explicit career-field boundary testing.
- Validation of questionnaire attribute selection.
- Rejection of invalid numerical ratings.
- Distinction between unknown and zero ratings.
- Unsupported career-field handling.
- Skill-gap behaviour verification.
- Career comparison boundary testing.
- Verification of POST response caching behaviour.
- Reusable test helpers and Flask test client.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Limited exact numerical score assertions | Medium |
| Multiple scenarios within individual test loops | Low |
| Limited independently specified expectations | Medium |
| No browser-based interaction tests | Medium |
| No measured code coverage report | Low |

### Proposed Action

Extend regression testing with independently specified
recommendation score expectations based on the controlled
verification scenarios.

Preserve the existing functional tests and repeat them
after implementation changes.

### Limitations

A 100 percent test pass rate does not imply 100 percent
code coverage or complete system correctness.

The existing suite does not independently establish
occupational validity, accessibility compliance or
perceived usability.

### Review Status

Source inspection completed.
Existing baseline test results reviewed.

No new tests or implementation changes have been applied.

## 7. Review of Dependencies and Documentation

### Reviewed Files

- requirements.txt
- README.md

### Supporting Documentation

- docs/dissertation-plan.md

### Strengths

- Minimal declared application dependencies.
- Documented installation and execution instructions.
- Explanation of career-field restrictions.
- Transparent description of recommendation calculations.
- Documented privacy considerations and limitations.
- Automated functional testing instructions.

### Identified Improvement Areas

| Issue | Priority |
|---|---|
| Dependencies are not pinned to exact versions | Medium |
| Tested Python and package versions not recorded | Medium |
| Deployment URL not included in README | Low |
| Limited version and change history | Low |

### Proposed Action

Record the verified development environment and
dependency versions to improve reproducibility.

Update the README with the deployed application
URL and relevant version information.

Maintain a change log documenting subsequent
application refinements and regression testing.

### Limitations

Dependency declarations were reviewed but no
dependency vulnerability audit was undertaken.

The local installed environment may differ from
the deployed Render environment.

### Review Status

### Verified Development Environment

- Operating system: macOS
- Python version: 3.14.3
- Flask version: 3.1.3
- Gunicorn: Not installed in the local environment
- Verification date: 26 December 2026

The local application uses the Flask development
server for development and functional testing.

The deployed environment and dependency versions
have not yet been independently verified.

### Review Status

Initial dependency and README inspection completed.
Local Python and Flask versions verified.

No dependencies or implementation files have
been modified.