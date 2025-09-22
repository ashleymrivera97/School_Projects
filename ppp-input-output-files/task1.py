from datetime import datetime

def filter_phone_calls(area_code, start_hour, end_hour, input_path, output_path):
    with open(input_path, 'r') as file, open(output_path, 'w') as output_file:
        for line in file:
            timestamp, phone_number = line.split('+')
            timestamp = timestamp.strip('+')[:-2] #removes last two characters from string ': '
            date_time = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
            if str(area_code) in phone_number[:7] and (start_hour <= date_time.hour and date_time.hour <= end_hour):
                if date_time.hour == end_hour and (date_time.minute > 0 or date_time.second > 0):
                    pass
                else:
                    output_file.writelines(line)



filter_phone_calls(653, 11, 19, r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\data\phone_calls.txt', r'C:\Users\ashle\github_files\School_Projects\ppp-input-output-files\data\phone_calls_filtered.txt')