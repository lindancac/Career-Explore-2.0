from flask import Flask, render_template, request

from model import (
    FEATURES,
    KEYS,
    EDUCATION,
    SUBJECTS,
    SKILL_GUIDES,
    subject_questions,
    field_careers,
    model,
)

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024


def profile_form(error=None, status=200):
    """Render the profile questionnaire with current form values."""
    groups = {}
    for key, label, group in FEATURES:
        groups.setdefault(group, []).append((key, label))
    return render_template('index.html', groups=groups, education=EDUCATION,
                           subjects=SUBJECTS, values=request.form, guides=SKILL_GUIDES, error=error,
                           active_keys=subject_questions(request.form.get('subject')), subject_fields={s: subject_questions(s) for s in SUBJECTS}), status


@app.after_request
def private_responses(response):
    if request.method == 'POST':
        response.headers['Cache-Control'] = 'no-store'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Referrer-Policy'] = 'same-origin'
    return response


@app.get('/')
def index():
    return profile_form()


@app.post('/edit')
def edit():
    return profile_form()


@app.post('/compare')
@app.post('/recommend')
def recommend():
    try:
        education = request.form['education']
        subject = request.form['subject']
        if education not in EDUCATION or subject not in SUBJECTS:
            raise ValueError
        required_keys = subject_questions(subject)
        values = {k: (None if request.form[k] == 'unknown' else int(request.form[k]))
                  if k in required_keys else None for k in KEYS}
        if any(v is not None and (v < 0 or v > 5) for v in values.values()):
            raise ValueError
    except (KeyError, ValueError):
        return profile_form('Please choose your education level and career field, and choose a rating from 0 to 5 or “Not sure / not assessed” for every displayed question.', 400)
    results = model.recommend(values, education, subject)
    selected = request.form.getlist('career')
    comparison = []
    comparison_error = None
    status = 200
    if request.path == '/compare':
        names = {r['career'] for r in results}
        if (
            not 2 <= len(selected) <= 3
            or len(set(selected)) != len(selected)
            or any(name not in names for name in selected)
        ):
            comparison_error = 'Choose two or three different careers from your results to compare.'
            status = 400
        else:
            comparison = [r for r in results if r['career'] in selected]
    profile = {k: 'unknown' if values[k] is None else values[k] for k in required_keys}
    profile.update(education=education, subject=subject)
    assessed = [values[k] for k in required_keys if values[k] is not None]
    return render_template('results.html', results=results, profile=profile,
                           comparison=comparison, comparison_error=comparison_error, selected=selected,
                           education=education, subject=subject,
                           empty_profile=bool(assessed) and not any(assessed),
                           unassessed_count=sum(values[k] is None for k in required_keys),
                           catalogue_count=len(field_careers(subject))), status


if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001)
