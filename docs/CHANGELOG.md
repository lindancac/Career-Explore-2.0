# Career Explorer Change Log

## 2026-12-30 — Usability-Driven Interface Refinement

### Added

- Structured visual guidance for the 0–5 skill-rating
  scale.
- Visual guidance for career interest ratings.
- Clearer distinction between zero ratings and
  "Not sure / not assessed".
- Visual breakdown of recommendation scores, including
  skill alignment, interest alignment, weighted base
  score and weakest-skill adjustment factor.
- Dedicated presentation of strengths and skill gaps.
- Visual comparison of current skill ratings against
  illustrative occupational targets.

### Improved

- Questionnaire navigation through an explicit
  "Continue to skills" button.
- Conditional visibility of questionnaire sections
  and the recommendation submission button.
- Readability and responsive presentation of
  recommendation results.

### Preserved

- Existing recommendation scoring algorithm.
- Occupational knowledge base and career profiles.
- Career field restrictions and input validation.
- Existing career comparison and profile editing
  functionality.

### Verification

- All 16 automated tests passed.
- All 10 manual live application verification
  checks passed.
- Successfully deployed to Render.

### Deployment

- Implementation commit: 70686ad
- Production branch: main
- Deployment date: 30 December 2026
- Deployment time: 03:40 AM

### Limitations

No subsequent participant-based usability study
was conducted. The refinements were technically
verified but improvements in perceived usability
have not been empirically established.

## 26 December 2026 - Code Quality Improvements

### Added
- Three recommendation regression tests.
- Baseline review documentation.
- Code quality review documentation.
- Code improvement plan.

### Improved
- Python code readability and organisation.
- Named constants for recommendation scoring weights.
- Career catalogue and questionnaire data formatting.
- JavaScript readability and keyboard navigation code.
- Project documentation.

### Removed
- Unnecessary empty directory.

### Preserved
- Recommendation scoring algorithm.
- Career profiles and skill targets.
- Existing application functionality.
- Original functional test cases.

### Verification
- Original functional tests: 13/13 passed.
- Updated test suite: 16/16 passed during development.
- Final verification completed on 26 December 2026.
- All 16 automated tests passed.
- See final-verification.md for verification details.

### Deployment Status
- These improvements were made locally.
- Deployment of the revised version has not been verified.

## 30 December 2026 - Production Deployment

- Preserved the original evaluated source version.
- Synchronised the revised source code with GitHub.
- Successfully deployed commit 5a4cbea to Render.
- Completed post-deployment functional verification.
- Confirmed the expected recommendation scores
  for the three controlled verification scenarios.

