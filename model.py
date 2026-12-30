"""Transparent, illustrative career matching for a dissertation prototype.

Profiles and weights are authored examples, not validated occupational data.
Scores measure alignment with these profiles, not employment probabilities.
"""
from field_catalogue import CAREERS, FIELD_CAREERS, ROLE_REFERENCES
from questionnaire_data import EXTRA_FEATURES, EXTRA_GUIDES
SKILL_WEIGHT = 0.70
INTEREST_WEIGHT = 0.30
MIN_GAP_FACTOR = 0.50
GAP_ALIGNMENT_WEIGHT = 0.50

FEATURES = [
    ('programming', 'Programming', 'Technical skills'),
    ('data_analysis', 'Data analysis and spreadsheets', 'Technical skills'),
    ('design', 'Design and digital content', 'Technical skills'),
    ('business', 'Business and financial analysis', 'Technical skills'),
    ('research', 'Research and evidence gathering', 'Technical skills'),
    ('project_tools', 'Project planning tools', 'Technical skills'),
    ('communication', 'Communication', 'Transferable skills'),
    ('teamwork', 'Teamwork', 'Transferable skills'),
    ('problem_solving', 'Problem solving', 'Transferable skills'),
    ('organisation', 'Organisation', 'Transferable skills'),
    ('creativity', 'Creativity', 'Transferable skills'),
    ('int_technology', 'Technology and software', 'Career interests'),
    ('int_business', 'Business and finance', 'Career interests'),
    ('int_creative', 'Creative work and media', 'Career interests'),
    ('int_people', 'Supporting and developing people', 'Career interests'),
    ('int_research', 'Research and discovery', 'Career interests'),
    ('int_operations', 'Planning and operations', 'Career interests'),
]
FEATURES += EXTRA_FEATURES
KEYS = [key for key, _, _ in FEATURES]
LABELS = {key: label for key, label, _ in FEATURES}
EDUCATION = ['Foundation / pre-university', 'Undergraduate', 'Postgraduate taught', 'Postgraduate research']
SUBJECTS = list(FIELD_CAREERS)


SKILL_GUIDES = {
    'programming': ('Write a small script with guidance.', 'Build and debug a small application independently.', 'Design a larger application and explain its testing.', 'Build a small tool and record how you tested it.'),
    'data_analysis': ('Enter data and use simple spreadsheet formulas.', 'Clean a dataset and explain patterns with charts.', 'Choose analysis methods and evaluate their limitations.', 'Clean a public dataset and present a chart with an explanation.'),
    'design': ('Adapt a template with guidance.', 'Create clear content or layouts for a defined audience.', 'Develop and evaluate a consistent design approach.', 'Create a sample page and ask someone to review its clarity.'),
    'business': ('Read a simple budget or business summary.', 'Analyse costs or a process and explain a recommendation.', 'Evaluate business alternatives and their assumptions.', 'Prepare a small budget and explain the main costs.'),
    'research': ('Find sources with guidance.', 'Compare credible sources and summarise evidence.', 'Design an investigation and critically evaluate evidence.', 'Compare three sources and write a short evidence summary.'),
    'project_tools': ('Update a task list with guidance.', 'Maintain a project schedule and track dependencies.', 'Coordinate plans, risks and progress across a team.', 'Create a task board with milestones and dependencies.'),
    'communication': ('Explain a familiar task with support.', 'Present ideas clearly and adapt them to an audience.', 'Communicate complex ideas and handle difficult questions.', 'Give a short presentation and request specific feedback.'),
    'teamwork': ('Complete an assigned group task with support.', 'Coordinate contributions and resolve routine disagreements.', 'Help a team work through complex collaboration problems.', 'Join a group task and reflect on how you supported others.'),
    'problem_solving': ('Follow a worked example to resolve a problem.', 'Compare possible solutions and test a chosen approach.', 'Solve unfamiliar problems and evaluate trade-offs.', 'Document a problem, two solutions and the result of a small test.'),
    'organisation': ('Follow a checklist with reminders.', 'Prioritise tasks and meet competing deadlines.', 'Manage complex workloads and adapt plans when priorities change.', 'Plan a week of tasks and review what helped you meet deadlines.'),
    'creativity': ('Adapt an existing idea with support.', 'Generate and develop several ideas for a task.', 'Create and evaluate original approaches under constraints.', 'Sketch three approaches to a familiar problem and develop one.'),
}


SKILL_GUIDES.update(EXTRA_GUIDES)

def field_careers(field):
    """Fail closed: a field has only the careers explicitly catalogued for it."""
    names = set(FIELD_CAREERS.get(field, []))
    return [career for career in CAREERS if career['career'] in names]


def subject_questions(subject):
    """Same catalogue boundary for technical, transferable and interest items."""
    keys = set()
    for career in field_careers(subject):
        keys.update(career['skills'])
        keys.update(career['interests'])
    return [key for key in KEYS if key in keys]


class CareerModel:
    def recommend(self, values, education, subject, top_k=5):
        results = []
        for career in field_careers(subject):
            # Unassessed values never mean zero or establish skill evidence.
            if any(values.get(k) is None for k in career['skills']):
                continue
            if any(values.get(k) is None for k in career['interests']):
                continue
            if not any(values[k] > 0 for k in career['interests']):
                continue
            if not any(values[k] > 0 for k in career['skills']):
                continue
            skills = [dict(key=k, label=LABELS[k], activity=SKILL_GUIDES[k][3], value=values[k], target=target)
                      for k, target in career['skills'].items()]
            interests = [dict(label=LABELS[k], value=values[k]) for k in career['interests']]
            skill_score = 100 * sum(min(values[k]/t, 1) for k,t in career['skills'].items()) / len(skills)
            interest_score = 100 * sum(i['value'] for i in interests) / (5*len(interests))
            # Field is a hard constraint, never a score bonus.
            # Education describes study stage; it is not a proxy for capability.
            base_score = SKILL_WEIGHT * skill_score + INTEREST_WEIGHT * interest_score
            weakest_alignment = min(min(values[k]/t, 1) for k, t in career['skills'].items())
            gap_factor = MIN_GAP_FACTOR + GAP_ALIGNMENT_WEIGHT * weakest_alignment
            score = base_score * gap_factor
            weakest = [s for s in skills if min(s['value']/s['target'], 1) == weakest_alignment]
            results.append(dict(**{k: v for k, v in career.items() if k != 'skills'}, score=round(score, 1), skill_score=round(skill_score, 1),
                                interest_score=round(interest_score, 1),
                                base_score=round(base_score, 1), readiness_factor=round(weakest_alignment * 100, 1), gap_factor=round(gap_factor * 100, 1),
                                weakest=weakest, developing=weakest_alignment < 1,
                                skills=skills, interest_analysis=interests,
                                reference=ROLE_REFERENCES.get(career['career']),
                                strengths=[s for s in skills if s['value'] >= s['target']],
                                gaps=sorted([s for s in skills if s['value'] < s['target']],
                                            key=lambda s:s['target']-s['value'], reverse=True),
                                education_note=f'At your {education.lower()} stage, discuss suitable entry routes, placements and further training with your university careers team.'))
        return sorted(results, key=lambda r:r['score'], reverse=True)[:top_k]


model = CareerModel()
