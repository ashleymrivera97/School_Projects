import os
import random
from datetime import datetime, timedelta

dev_data_dir = r'C:\Users\ashle\PycharmProjects\ml_practice\toy_data'
def create_dev_set(full_data_dir, dev_data_dir, ratio=10):
    os.makedirs(dev_data_dir, exist_ok=True)
    for file_name in sorted(os.listdir(full_data_dir)):
        with open(f'{full_data_dir}/{file_name}') as file_full,\
                open(f'{dev_data_dir}/{file_name}', 'w') as file_dev:
            for line in file_full:
                rand_num = random.randint(0, 100)
                if rand_num < ratio:
                    file_dev.write(line)



############################### TODO 1 ############################
toy_data = r'C:\Users\ashle\PycharmProjects\ml_practice\toy_data'


def load_phone_calls_dict(data_dir):

    phone_calls_dict = {}
    phone_data = []
    
    

    for file_name in os.listdir(data_dir):
        with open(f'{data_dir}/{file_name}') as phone_file:
            phone_data.extend(phone_file.readlines())

    for data in phone_data:

        # parse variables
        date_time, phone_number = data.split(': ')
        phone_number_key = phone_number.rstrip('\n')
        area_code = phone_number[3:6]
        timestamp = datetime.strptime(date_time, '%Y-%m-%d %H:%M:%S')

        if (0 <= timestamp.hour and timestamp.hour < 6):
            if area_code in phone_calls_dict:
                if phone_number_key in phone_calls_dict[area_code]:
                    phone_calls_dict[area_code][phone_number_key].append(timestamp)
                    
                else:
                    added_number_dict = {}
                    timestamp_list = []
                    timestamp_list.append(timestamp)
                    added_number_dict[phone_number_key] = timestamp_list
                    phone_calls_dict[area_code].update(added_number_dict)
            else:
                timestamp_list = []
                phone_number_dict = {}
                timestamp_list.append(timestamp)
                phone_number_dict[phone_number_key] = timestamp_list
                phone_calls_dict[area_code] = phone_number_dict

    return phone_calls_dict


########################## TODO 2 ##############################
def generate_phone_call_counts(phone_calls_dict):

    call_count_dict = {}
    for area_code, phone_data_dict in phone_calls_dict.items():
        for key, val in phone_data_dict.items():
            call_count_dict[key] = len(val)

    return call_count_dict


################## TODO 3 ######################################
def call_count_key(item):
    return item[1]

def phone_number_key(item):
    return item[0]

def most_frequently_called(phone_call_counts, top_n):
    top_called = []

    for phone_number, counts in phone_call_counts.items():
        top_called.append((phone_number, counts))

    top_called = sorted(top_called, key=phone_number_key)
    top_called = sorted(top_called, key=call_count_key, reverse=True)[:top_n]
    
    return top_called

################# TODO 4 ########################################
out_file_path = r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\output.txt'

def export_phone_call_counts(most_frequent_list, out_file_path):
    with open (out_file_path, 'w') as file:
        for tup in most_frequent_list:
            file.write(f'{tup[0]}: {tup[1]}\n')
            #print(f'{tup[0]}: {tup[1]}')

################## TODO 5 ####################################

def export_redials_report(phone_calls_dict, report_dir):

    os.makedirs(report_dir, exist_ok=True)

    for area_code, ac_data in phone_calls_dict.items():

        with open(f'{report_dir}/{area_code}.txt', 'w') as file_dev:

            for phone_number, call_data in ac_data.items():
                sorted_call_data = sorted(call_data)

                for index in range(len(sorted_call_data) - 1):
                    timestamp_1 = sorted_call_data[index]
                    timestamp_2 = sorted_call_data[index + 1]
                    time_delta = timestamp_2 - timestamp_1
                    sec_diff = time_delta.total_seconds()

                    if sec_diff < 600:
                        
                        td = str(timedelta(seconds=sec_diff))
                        timestamp_2 = str(timestamp_2)
                        file_dev.write(f'{phone_number}: {timestamp_1} -> {timestamp_2[11:]} ({td[2:]})\n')
                    
dev_data_dir = r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\zZz_dev_set'
out_file_path = r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\most_frequent.txt'
out_file_path2 = r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\redial_reports'
toy_data = r'C:\Users\ashle\PycharmProjects\ml_practice\toy_data'
practice_data = load_phone_calls_dict(dev_data_dir)
#call_data = generate_phone_call_counts(practice_data)
#top_called = most_frequently_called(call_data, 10)
#export_phone_call_counts(top_called, out_file_path)
export_redials_report(practice_data, out_file_path2)



        
















def test_phone_calls_dict_keys():
    key_set = set(load_phone_calls_dict(toy_data).keys())
    assert key_set == {'761', '892'}

def test_phone_numbers():
    phone_calls_dict = load_phone_calls_dict(toy_data)
    assert '+1(761)823-1060' in phone_calls_dict['761']
    assert '+1(892)532-9243' in phone_calls_dict['892']




