import yaml
from pathlib import Path
from validate import validate_profile

ROOT = Path(__file__).resolve().parent.parent


def good_profile():
	with open(ROOT / 'profiles' / 'example-small-company.yaml') as f:
		return yaml.safe_load(f)


def test_example_profile_is_valid():
	assert validate_profile(good_profile()) == []


def test_missing_field_is_reported():
	p = good_profile()
	del p['governance']['incident_contact']
	errors = validate_profile(p)
	assert 'governance.incident_contact is missing.' in errors


def test_bool_is_not_accepted_as_a_number():
	p = good_profile()
	p['governance']['review_months'] = True
	errors = validate_profile(p)
	assert 'governance.review_months must be a whole number.' in errors


def test_empty_approved_list_is_rejected():
	p = good_profile()
	p['tools']['approved'] = []
	errors = validate_profile(p)
	assert 'tools.approved must list at least one tool.' in errors


def test_zero_review_months_is_rejected():
	p = good_profile()
	p['governance']['review_months'] = 0
	errors = validate_profile(p)
	assert 'governance.review_months must be 1 or greater.' in errors

def test_unknown_framework_is_rejected():
	p = good_profile()
	p['compliance']['frameworks'] = ['not_a_framework']
	errors = validate_profile(p)
	assert any('unknown value' in e for e in errors)

def test_empty_framework_list_is_valid():
	p = good_profile()
	p['compliance']['frameworks'] = []
	assert validate_profile(p) == []


