# Career Explorer - Usability Improvement Plan

## 1. Purpose

This refinement phase addresses usability improvement
priorities identified through the formative usability study.

The objective is to improve the user experience while
preserving the established recommendation mechanism.

## 2. Selected Improvements

### UX-01: Skill-Rating Guidance

- Review existing rating instructions.
- Improve the clarity of proficiency-level guidance.
- Clarify the distinction between zero and an
  unassessed skill.

### UX-02: Recommendation Score Visualisation

- Review the existing score explanations.
- Improve visual presentation of skill and interest alignment.
- Explain the weakest-skill adjustment factor.
- Preserve the existing scoring calculations.

### UX-03: Strength and Skill-Gap Presentation

- Improve the visual distinction between strengths
  and development needs.
- Present current ratings and skill targets clearly.
- Preserve the existing skill-gap calculations.

## 3. Scope

The planned changes primarily concern interface design,
information presentation and user interaction.

The recommendation algorithm, career profiles and
scoring weights will remain unchanged.

## 4. Verification Plan

- Run all 16 existing automated tests.
- Conduct manual browser-based testing.
- Verify recommendation score consistency.
- Check accessibility and responsive presentation.
- Capture before-and-after screenshots.
- Record implementation changes in the change log.

## 5. Expected Outcome

The proposed refinements aim to address the selected
usability improvement priorities.

Their implementation will be verified through technical
and manual testing. Improved participant-perceived
usability will not be claimed without further evidence.

## 6. Status

- Improvement priorities: Selected
- Implementation: Pending
- Verification: Pending
- Deployment: Pending
- Dissertation update: Pending
## Implementation Outcomes

All three selected usability improvement priorities
were implemented on 30 December 2026.

| ID | Improvement | Implementation status |
|---|---|---|
| UX-01 | Skill-rating guidance | Completed |
| UX-02 | Recommendation score visualisation | Completed |
| UX-03 | Strength and skill-gap presentation | Completed |

### Additional Navigation Refinement

An explicit "Continue to skills" button was introduced
to improve the transition between education and career
field selection and the questionnaire.

The final recommendation button remains hidden until
the questionnaire is displayed.

### Technical Verification

- All 16 automated tests passed.
- Python syntax checks passed.
- Git diff checks passed.
- All 10 manual live application verification checks passed.
- The recommendation algorithm and occupational profiles
  remained unchanged.

### Version and Deployment

- Development branch: usability-refinement
- Implementation commit: 70686ad
- Production branch: main
- Deployment platform: Render
- Deployment date: 30 December 2026
- Deployment time: 03:40 AM
- Deployment status: Successful

### Evaluation Limitations

The refinements were informed by the formative
usability study involving four participants.

However, the revised interface was not evaluated
through a second participant-based usability study.

The verification results establish successful
implementation and preservation of tested system
behaviour rather than empirical evidence of
improved perceived usability.