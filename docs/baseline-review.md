# Career Explorer - Pre-Refinement Baseline Review

## 1. Project Information

- Application: Career Explorer
- Developer: Nay Chi Aye Chan
- Institution: Aston University
- Programme: MSc Computer Science
- Baseline review date: 26 December 2026
- GitHub repository:
  https://github.com/lindancac/Career-Explore-2.0
- GitHub snapshot commit: db8eee9
- Deployment:
  https://career-explore-2-0.onrender.com

## 2. Source Code Preservation

A local backup named career_xai_baseline was created
before undertaking code quality review and refinement.

The working source code was compared against the
downloaded GitHub repository snapshot.

## 3. Source Code Comparison

- Python application files: Identical
- Career catalogue: Identical
- Questionnaire definitions: Identical
- HTML templates: Identical
- JavaScript files: Identical
- Automated testing code: Identical
- CSS: Whitespace differences detected
- Non-whitespace CSS content: Identical
- Additional local files and directories:
  .github, .gitignore and {templates,static}

The CSS comparison does not independently establish
visual or behavioural equivalence.

The deployed Render commit has not yet been verified.

## 4. Automated Functional Testing

Command:

python3 -m unittest discover -s tests -v

Results:

- Total tests: 13
- Passed: 13
- Failed: 0
- Errors: 0
- Pass rate: 100%
- Execution time: 0.145 seconds
- Overall result: OK

## 5. Purpose of the Baseline

This baseline establishes a documented reference
point for subsequent code quality review and
application refinement.

The existing test suite will be executed again
after implementation changes to identify potential
functional regressions.

## 6. Limitations

Successful execution of the existing tests does not
establish complete software correctness, occupational
validity, security compliance or perceived usability.

Further code inspection, browser-based verification
and appropriate evaluation remain necessary.