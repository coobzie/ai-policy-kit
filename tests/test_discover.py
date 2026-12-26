from discover import domain_matches, find_services, split_by_approval, approved_but_unseen, load_services, parse_domains, read_domains

SERVICES = [{'name': 'ChatGPT', 'domains': ['chatgpt.com']}]


def test_exact_match():
	assert domain_matches('chatgpt.com', 'chatgpt.com')


def test_subdomain_match():
	assert domain_matches('www.chatgpt.com', 'chatgpt.com')


def test_lookalike_suffix_rejected():
	assert not domain_matches('notchatgpt.com', 'chatgpt.com')


def test_lookalike_prefix_rejected():
	assert not domain_matches('chatgpt.com.evil.example', 'chatgpt.com')


def test_find_services_ignores_trap_domains():
	found = find_services(['chatgpt.com', 'notchatgpt.com'], SERVICES)
	assert found == {'ChatGPT': {'chatgpt.com'}}


def test_unapproved_service_is_flagged_as_shadows():
	found = {'ChatGPT': {'chatgpt.com'}, 'Claude': {'claude.ai'}}
	ok, shadow = split_by_approval(found, ['ChatGPT Team'])
	assert 'ChatGPT' in ok
	assert 'Claude' in shadow

def test_unseen_tool_is_listed():
	found = {'ChatGPT': {'chatgpt.com'}}
	approved = ['ChatGPT Team', 'Microsoft Copilot']
	assert approved_but_unseen(found, approved) == ['Microsoft Copilot']

def test_no_unseen_tools_gives_empty_list():
	found = {'ChatGPT': {'chatgpt.com'}, 'Microsoft Copilot': {'copilot.microsoft.com'}}
	approved = ['ChatGPT Team', 'Microsoft Copilot']
	assert approved_but_unseen(found, approved) == []

def test_nothing_seen_means_every_approved_tool_is_unseen():
	approved = ['ChatGPT Team', 'Microsoft Copilot']
	assert approved_but_unseen({}, approved) == approved

def test_every_service_entry_is_well_formed():
	for service in load_services():
		assert service['name'].strip(), 'service name must not be blank'
		assert service['domains'], 'no domains listed for ' + service['name']
		for d in service['domains']:
			assert d == d.lower(), 'domain must be lowercase: ' + d
			assert ' ' not in d, 'domain must not contain spaces: ' + d
			assert not d.startswith('.'), 'domain must not start with a dot: ' + d
			assert '/' not in d, 'domain must not contain a path or scheme: ' + d

def test_no_domain_is_listed_under_two_services():
	all_domains = []
	for service in load_services():
		all_domains.extend(service['domains'])
	assert len(all_domains) == len(set(all_domains)), 'a domain appears more than once'

def test_parse_domains_cleans_input():
	text = '# comment\n\nChatGPT.com\n  www.claude.ai.  \n'
	assert parse_domains(text) == ['chatgpt.com', 'www.claude.ai']

def test_read_domains_matches_parse_domains(tmp_path):
	f = tmp_path / 'domains.txt'
	f.write_text('Example.com\n')
	assert read_domains(str(f)) == ['example.com']


