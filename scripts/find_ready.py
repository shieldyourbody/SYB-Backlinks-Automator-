import json

data = json.load(open('/tmp/prospects.json'))
ps = [p for p in data['prospects'] if p['status'] not in ('email_sent',) and p.get('outcome_tag') is None and int(p.get('contact_count', 0)) > 0]
for p in ps[:5]:
    print(p['id'], '|', p['domain'], '|', p['contact_count'], 'contacts')
print('Total:', len(ps))
