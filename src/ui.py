import streamlit as st
from render import render_policy
from validate import validate_profile, ALLOWED_FRAMEWORKS
from discover import parse_domains, find_services, split_by_approval, approved_but_unseen, load_services

st.title('AI Policy Kit')
st.warning('The output is a draft and is not legal advice. Review it against local laws and industry requirements before adopting.')

with st.form('profile'):
	st.subheader('Company')
	company_name = st.text_input('Company name')
	industry = st.text_input('Industry, for example healthcare')

	st.subheader('Data')
	customer_data = st.checkbox('We handle customer data')
	health_data = st.checkbox('We handle health data')
	source_code = st.checkbox('We handle source code')
	uploads = st.checkbox('Employees may upload documents to AI tools')

	st.subheader('Tools')
	approved_text = st.text_area('Approved AI tools, one per line')
	personal_ok = st.checkbox('Personal AI accounts are allowed')
	notetakers = st.checkbox('AI meeting notetakers are used')

	st.subheader('Decisions')
	hiring = st.checkbox('AI is used in hiring')
	customer_decisions = st.checkbox('AI is used in decisions about customers')

	st.subheader('Governance')
	owner = st.text_input('Policy owner, a role or name')
	contact = st.text_input('Incident contact, an email or phone number')
	report_hours = st.number_input('Report incident within this many hours', min_value=1, value=24, step=1)
	review_months = st.number_input('Review the policy every this many months', min_value=1, value=12, step=1)
	frameworks = st.multiselect('Regulatory frameworks that apply', ALLOWED_FRAMEWORKS)

	st.subheader('Discovery (optional)')
	uploaded = st.file_uploader('Domain list, a .txt file with one domain per line', type='txt')
	
	submitted = st.form_submit_button('Generate policy')

if submitted:
	profile = {
		'company': {'name': company_name, 'industry': industry},
		'data': {
			'handles_customer_data': customer_data,
			'handles_health_data': health_data,
			'handles_source_code': source_code,
			'upload_documents_to_ai': uploads,
		},
		'tools': {
			'approved': [line.strip() for line in approved_text.splitlines() if line.strip()],
			'personal_accounts_allowed': personal_ok,
			'ai_notetakers': notetakers,
		},
		'decisions': {
			'ai_used_in_hiring': hiring,
			'ai_used_in_customer_decisions': customer_decisions,
		},
		'governance': {
			'policy_owner': owner,
			'incident_contact': contact,
			'incident_report_hours': int(report_hours),
			'review_months': int(review_months),
		},
		'compliance': {'frameworks': frameworks},
	}

	errors = validate_profile(profile)
	if errors:
		for e in errors:
			st.error(e)
	else:
		text = render_policy(profile)
		st.success('Policy generated.')
		st.download_button('Download policy', data=text, file_name='policy.md', mime='text/markdown')
		st.markdown(text)
		if uploaded is not None:
			domains = parse_domains(uploaded.getvalue().decode('utf-8', errors='replace'))
			approved = profile['tools']['approved']
			found = find_services(domains, load_services())
			ok, shadow = split_by_approval(found, approved)
			missing = approved_but_unseen(found, approved)
			
			lines = ['Approved AI services seen on the network:']
			lines += [' - ' + n + ' (' + ', '.join(sorted(ok[n])) + ')' for n in sorted(ok)] or [' - none']
			lines += ['', 'AI services seen but NOT on the approved list:']
			lines += [' - ' + n + ' (' + ', '.join(sorted(shadow[n])) + ')' for n in sorted(shadow)] or [' - none']
			lines += ['', 'Approved tools not seen on the network:']
			lines += [' - ' + t for t in missing] or [' - none']
			lines += ['', 'Note: not seen does not prove a tool is unused. It may be used from other networks or devices.']
			
			st.subheader('AI service discovery')
			st.text('\n'.join(lines))	
