from render import render_policy
from test_validate import good_profile
from validate import validate_profile

def test_company_name_in_output():
	text = render_policy(good_profile())
	assert 'Example Company' in text	

def test_source_code_clause_follows_the_flag():
	p = good_profile()
	p['data']['handles_source_code'] = True
	assert 'intellectual property' in render_policy(p)
	p['data']['handles_source_code'] = False
	assert 'intellectual property' not in render_policy(p)

def test_hiring_clause_appears_without_customer_clause():
	p = good_profile()
	p['decisions']['ai_used_in_hiring'] = True
	p['decisions']['ai_used_in_customer_decisions'] = False
	text = render_policy(p)
	assert 'Hiring and employment' in text
	assert 'Customer decisions' not in text

def test_no_ai_decisions_statement_when_both_flags_false():
	p = good_profile()
	p['decisions']['ai_used_in_hiring'] = False
	p['decisions']['ai_used_in_customer_decisions'] = False
	assert 'does not use AI' in render_policy(p)

def test_all_flags_true_and_all_flags_false_render_cleanly():
	for value in (True, False):
		for frameworks in (['hipaa', 'pci_dss'], []):
			p = good_profile()
			for section in ('data', 'decisions'):
				for key in p[section]:
					p[section][key] = value
			for key in ('personal_accounts_allowed', 'ai_notetakers'):
				p['tools'][key] = value
			p['compliance']['frameworks'] = frameworks
			assert validate_profile(p) == []
			text = render_policy(p)
			assert len(text) > 0
			assert '\n,' not in text

def test_hipaa_clause_appears_without_pci():
	p = good_profile()
	p['compliance']['frameworks'] = ['hipaa']
	text = render_policy(p)
	assert 'HIPAA' in text
	assert 'PCI DSS' not in text

def test_both_frameworks_appear():
	p = good_profile()
	p['compliance']['frameworks'] = ['hipaa', 'pci_dss']
	text = render_policy(p)
	assert 'HIPAA' in text
	assert 'PCI DSS' in text

def test_no_framework_fallback_statement():
	p = good_profile()
	p['compliance']['frameworks'] = []
	text = render_policy(p)
	assert 'No specific regulatory framework' in text
	assert 'HIPAA' not in text

def test_industry_label_appears_in_header():
	p = good_profile()
	p['company']['industry'] = 'healthcare'
	assert 'healthcare' in render_policy(p)
