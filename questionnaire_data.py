"""Authored questionnaire extensions; not a validated instrument or dataset import.

O*NET informs the distinction between skills and interests. Fashion/engineering
items also draw on the occupation topics linked below. Wording, targets, subject
mappings and all other items are project design assumptions requiring review.
"""
# Occupational context references (not an imported dataset):
# https://www.onetcenter.org/content.html
# https://www.onetonline.org/link/summary/27-1022.00
# https://www.onetonline.org/link/summary/17-2141.00
# key, label, beginner example, intermediate example, advanced example, activity
TECHNICAL_ITEMS = [
    ('fashion_sketching', 'Fashion sketching and collection concepts', 'Sketch a garment from a reference with support.', 'Develop and explain a small set of garment concepts.', 'Develop a coherent collection concept and evaluate design alternatives.', 'Create three garment sketches with a short concept statement.'),
    ('textiles', 'Textile and fabric selection', 'Recognise common fabrics with guidance.', 'Compare fabrics for a garment and explain your selection.', 'Evaluate fabric choices against construction, use and sustainability constraints.', 'Compare three fabrics for one garment and explain the trade-offs.'),
    ('pattern_cutting', 'Pattern cutting and garment construction', 'Follow a simple pattern with guidance.', 'Adapt a basic pattern and construct a sample independently.', 'Develop and refine a complex pattern through fit testing.', 'Make a paper pattern or supervised sample and record improvements.'),
    ('cad', 'CAD and technical drawings', 'Read a simple drawing or edit a CAD example with support.', 'Produce a dimensioned drawing or model for a small design.', 'Develop and review technical models against a design brief.', 'Create a dimensioned drawing or CAD model and explain its assumptions.'),
    ('engineering_testing', 'Engineering testing and measurement', 'Follow a supervised measurement procedure.', 'Plan a basic test and interpret measurements.', 'Evaluate test uncertainty, limitations and design implications.', 'Write a safe test plan using simulated measurements and interpret the results.'),
    ('lesson_planning', 'Learning activity and lesson planning', 'Follow a supplied activity plan with guidance.', 'Plan a learning activity with clear objectives and resources.', 'Adapt a sequence of activities based on learner feedback.', 'Design a short learning activity and explain how you would check understanding.'),
    ('inclusive_learning', 'Inclusive learning support', 'Identify an accessibility need in an example with guidance.', 'Adapt learning materials for different needs in a sample scenario.', 'Evaluate inclusive approaches and explain their limits.', 'Adapt a fictional learning activity for two different access needs.'),
    ('marketing', 'Campaign planning and audience analysis', 'Identify the audience of an example campaign.', 'Plan a campaign with an audience, message and measures.', 'Evaluate campaign alternatives using evidence and constraints.', 'Draft a campaign plan and explain how its outcomes could be measured.'),
    ('accounting', 'Budgeting and financial reporting', 'Read a simple budget with guidance.', 'Prepare a budget and explain variances.', 'Evaluate financial assumptions and reporting limitations.', 'Prepare a fictional budget and a short variance report.'),
    ('legal_research', 'Legal research and document handling', 'Locate a supplied legal source with guidance.', 'Organise sources and summarise a fictional legal issue.', 'Compare legal sources critically and document research limitations.', 'Summarise public sources on a fictional issue without giving legal advice.'),
    ('event_planning', 'Event and visitor-experience planning', 'Follow a supplied event checklist.', 'Develop an event schedule with budget and access needs.', 'Evaluate event plans against operational risks and feedback.', 'Plan a fictional visitor event with a schedule and accessibility checklist.'),
    ('environmental_assessment', 'Environmental impact and sustainability assessment', 'Identify example impacts with guidance.', 'Compare impacts using a simple evidence-based framework.', 'Evaluate assessment assumptions and competing environmental objectives.', 'Compare two campus sustainability ideas and document the evidence needed.'),
    ('sport_programming', 'Sport and activity programme planning', 'Follow a supervised example activity plan.', 'Draft an inclusive activity programme for a fictional group.', 'Evaluate programme alternatives and identify where specialist input is needed.', 'Draft an activity schedule for a fictional group; seek qualified review before delivery.'),
]
INTEREST_ITEMS = [
    ('int_fashion', 'Developing fashion and textile concepts'),
    ('int_engineering', 'Designing and testing physical products'),
    ('int_teaching', 'Planning learning activities and supporting learners'),
    ('int_marketing', 'Creating campaigns and understanding audiences'),
    ('int_finance', 'Working with budgets and financial information'),
    ('int_legal', 'Investigating legal issues and organising documents'),
    ('int_events', 'Organising events and visitor experiences'),
    ('int_environment', 'Investigating environmental problems'),
    ('int_sport', 'Organising sport and recreation activities'),
]
EXTRA_FEATURES = [
    (key, label, 'Technical skills')
    for key, label, *_ in TECHNICAL_ITEMS
]

EXTRA_FEATURES += [
    (key, label, 'Career interests')
    for key, label in INTEREST_ITEMS
]

EXTRA_GUIDES = {
    key: tuple(examples)
    for key, label, *examples in TECHNICAL_ITEMS
}
