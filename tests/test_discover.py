from discover import domain_matches, find_services, split_by_approval, approved_but_unseen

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
