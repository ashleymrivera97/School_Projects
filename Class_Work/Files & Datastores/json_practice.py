import json
from datetime import datetime

sample_string = '{"name": "John Smith", ' +\
'"birthyear": 1998, "active": true, ' +\
'"webpage": null}'

sample_file = r'C:\Users\ashle\github_files\School_Projects\Class_Work\Files & Datastores\sample.json'

member = json.loads(sample_string) # .loads used on JSON strings only

age = datetime.now().year - member['birthyear']

print(member)
print('--------------------------')
print(member['name'] + ' is ' + str(age) + ' years old')

# Testing .load for JSON files

with open(sample_file, 'r') as sites_file:
    sites = json.load(sites_file)

print(f'\n{'*' * 70}\n{sites}\n ')

data1 = json.dumps([1,2,3, {'4': 5, '6': 7}])
data2 = json.dumps([4,5,6, {'4': 5, '6': 7}])
print(data1)
with open('trial.json', 'w') as json_file:
    data = json.dump(data1, json_file, ensure_ascii=False)