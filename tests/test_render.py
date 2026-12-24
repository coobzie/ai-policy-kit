from render import render_policy
from test_validate import good_profile


def test_company_name_in_output():
	text = render_policy(good_profile())
	assert 'Example Company' in text	
