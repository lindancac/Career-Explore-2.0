import unittest
from html.parser import HTMLParser
from app import app
from model import (CAREERS, EDUCATION, KEYS, SUBJECTS, SKILL_GUIDES,
                   field_careers, subject_questions, model)
from field_catalogue import FIELD_CAREERS


class QuestionParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.enabled = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'select' and attrs.get('name') in KEYS and 'disabled' not in attrs:
            self.enabled.add(attrs['name'])


class MatchingTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def values(self, rating=5):
        return dict.fromkeys(KEYS, rating)

    def results(self, field, values=None):
        return model.recommend(self.values() if values is None else values,
                               EDUCATION[1], field, top_k=len(CAREERS))

    def form(self, field, rating='3'):
        return {**dict.fromkeys(subject_questions(field), rating),
                'education': EDUCATION[1], 'subject': field}

    def test_every_field_is_an_explicit_strict_boundary(self):
        self.assertEqual(set(SUBJECTS), set(FIELD_CAREERS))
        names = {c['career'] for c in CAREERS}
        for field, allowed in FIELD_CAREERS.items():
            self.assertTrue(set(allowed) <= names)
            results = self.results(field)
            self.assertEqual({r['career'] for r in results}, set(allowed))
            self.assertTrue(all(0 <= r['score'] <= 100 for r in results))
            self.assertEqual(results, sorted(results, key=lambda r: r['score'], reverse=True))

    def test_education_never_returns_data_or_project_roles(self):
        names = {r['career'] for r in self.results('Education')}
        self.assertEqual(names, {'Education Programme Assistant', 'Teaching Assistant'})
        for unwanted in ['Data Analyst', 'Software Developer', 'Sport Programme Assistant', 'Project Coordinator']:
            self.assertNotIn(unwanted, names)

    def test_all_three_sections_follow_exact_catalogue_requirements(self):
        self.assertEqual(len(KEYS), len(set(KEYS)))
        for field in SUBJECTS:
            expected = set()
            for career in field_careers(field):
                expected.update(career['skills'])
                expected.update(career['interests'])
                self.assertTrue(set(career['skills']) <= set(SKILL_GUIDES))
            self.assertEqual(set(subject_questions(field)), expected)
        for field in ['Fashion and textiles', 'Education', 'Engineering']:
            self.assertNotIn('programming', subject_questions(field))
        self.assertIn('pattern_cutting', subject_questions('Fashion and textiles'))
        self.assertIn('lesson_planning', subject_questions('Education'))
        self.assertIn('cad', subject_questions('Engineering'))

    def test_rendered_questions_and_validation_for_all_fields(self):
        for field in SUBJECTS:
            form = self.form(field)
            parser = QuestionParser()
            parser.feed(self.client.post('/edit', data=form).get_data(as_text=True))
            self.assertEqual(parser.enabled, set(subject_questions(field)))
            result = self.client.post('/recommend', data=form)
            self.assertEqual(result.status_code, 200, field)
            self.assertEqual(result.headers['Cache-Control'], 'no-store')
            if subject_questions(field):
                del form[subject_questions(field)[0]]
                self.assertEqual(self.client.post('/recommend', data=form).status_code, 400)

    def test_unknown_and_uncovered_fields_fail_closed(self):
        self.assertEqual(self.results('Unknown field'), [])
        for field in ['Other / interdisciplinary', 'Architecture and built environment']:
            self.assertEqual(subject_questions(field), [])
            page = self.client.post('/recommend', data=self.form(field))
            self.assertIn(b'This field is not covered yet', page.data)
            self.assertNotIn(b'id="comparison-form"', page.data)
        self.assertEqual(self.client.post('/recommend', data=self.form('Unknown field')).status_code, 400)

    def test_forged_scope_and_unrelated_answers_cannot_expand_results(self):
        form = {**self.values(), 'education': EDUCATION[1], 'subject': 'Fashion and textiles', 'questionnaire_scope': 'all'}
        page = self.client.post('/recommend', data=form)
        self.assertEqual(page.status_code, 200)
        self.assertNotIn(b'Data Analyst', page.data)
        self.assertNotIn(b'Software Developer', page.data)
        self.assertIn(b'Pattern Cutting Assistant', page.data)
        form['programming'] = 'invalid unrelated value'
        self.assertEqual(self.client.post('/recommend', data=form).status_code, 200)

    def test_unknown_is_distinct_from_zero_and_retained(self):
        form = self.form('Fashion and textiles')
        form['textiles'] = 'unknown'
        page = self.client.post('/recommend', data=form)
        self.assertEqual(page.status_code, 200)
        self.assertIn(b'name="textiles" value="unknown"', page.data)
        edited = self.client.post('/edit', data=form)
        self.assertIn(b'value="unknown" selected', edited.data)
        values = self.values()
        values['textiles'] = None
        names = {r['career'] for r in self.results('Fashion and textiles', values)}
        self.assertNotIn('Fashion Design Assistant', names)
        self.assertIn('Fashion Visual Merchandising Assistant', names)

    def test_invalid_ratings_rejected(self):
        form = self.form('Fashion and textiles')
        for invalid in ['', 'bad', '-1', '6', '2.5']:
            self.assertEqual(self.client.post('/recommend', data={**form, 'textiles': invalid}).status_code, 400)

    def test_no_experience_is_a_visible_gap_not_job_readiness(self):
        values = self.values()
        full = self.results('Computing and technology', values)
        values['programming'] = 0
        weak = next(r for r in self.results('Computing and technology', values) if r['career'] == 'Software Developer')
        self.assertTrue(weak['developing'])
        self.assertEqual(weak['gap_factor'], 50)
        self.assertTrue(any(g['key'] == 'programming' for g in weak['gaps']))
        self.assertLess(weak['score'], next(r['score'] for r in full if r['career'] == 'Software Developer'))

    def test_no_skill_evidence_or_no_interest_has_no_ranked_matches(self):
        values = self.values(0)
        self.assertEqual(self.results('Education', values), [])
        values.update({key: 5 for key in KEYS if key.startswith('int_')})
        self.assertEqual(self.results('Education', values), [])
        values = self.values()
        values.update({key: 0 for key in KEYS if key.startswith('int_')})
        self.assertEqual(self.results('Fashion and textiles', values), [])

    def test_no_results_and_comparison_boundaries(self):
        page = self.client.post('/recommend', data=self.form('Education', '0'))
        self.assertIn(b'No career options meet', page.data)
        self.assertNotIn(b'id="comparison-form"', page.data)
        form = self.form('Education', '5')
        page = self.client.post('/recommend', data=form)
        self.assertIn(b'id="comparison-form"', page.data)
        names = FIELD_CAREERS['Education']
        self.assertEqual(self.client.post('/compare', data={**form, 'career': names}).status_code, 200)
        for selection in [[names[0]], ['Data Analyst', names[0]], [names[0], names[0]]]:
            self.assertEqual(self.client.post('/compare', data={**form, 'career': selection}).status_code, 400)

    def test_single_result_and_initial_form(self):
        page = self.client.post('/recommend', data=self.form('Law', '5'))
        self.assertIn(b'Legal Operations Assistant', page.data)
        self.assertNotIn(b'id="comparison-form"', page.data)
        page = self.client.get('/')
        parser = QuestionParser()
        parser.feed(page.get_data(as_text=True))
        self.assertEqual(parser.enabled, set())
        self.assertNotIn(b'Show all skills and interests', page.data)

    def test_unrelated_ratings_cannot_change_rankings(self):
        original = self.results('Education')
        changed = self.values()
        for key in set(KEYS) - set(subject_questions('Education')):
            changed[key] = 0
        self.assertEqual(original, self.results('Education', changed))


if __name__ == '__main__':
    unittest.main()
