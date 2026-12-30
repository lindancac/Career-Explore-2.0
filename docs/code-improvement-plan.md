# Career Explorer - Code Improvement Plan

## 1. Purpose

The purpose of this improvement plan is to enhance
source code readability, maintainability, reproducibility
and regression testing while preserving the existing
functional behaviour of Career Explorer.

## 2. Essential Improvements

- Add numerical regression tests for the controlled
  recommendation verification scenarios.
- Preserve the original source code baseline.
- Verify the deployed application version.
- Review unnecessary local files and directories.

## 3. Recommended Improvements

- Standardise Python code formatting.
- Improve function documentation where necessary.
- Introduce named constants for scoring weights.
- Improve career catalogue and questionnaire readability.
- Review HTML and JavaScript formatting.
- Update the README with verified environment details.
- Document implementation changes.

## 4. Deferred Changes

- Modification of recommendation scoring rules.
- Changes to illustrative career skill targets.
- Major architectural restructuring.
- Introduction of machine-learning functionality.
- Expansion of career catalogue coverage.
- Major user interface redesign.
- Untested production dependency updates.

## 5. Regression Testing Strategy

The existing thirteen automated tests must continue
to pass following implementation changes.

Additional regression tests will verify the following
Software Developer recommendation scores:

- Scenario A: 77.3%
- Scenario B: 82.4%
- Scenario C: 100.0%

Relevant browser-based checks will also be performed
to verify questionnaire behaviour, recommendation
presentation and career comparison functionality.

## 6. Change Management

Changes will be implemented incrementally and tested
before deployment.

The original evaluated source code snapshot will be
preserved.

Usability-driven changes will be considered separately
following analysis of the participant feedback.

## 7. Current Status

Improvement priorities established.

No implementation changes have been applied.