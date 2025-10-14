import csv

# make sure terminal is set to "Files & Datastores" directory

file_path = r'C:\Users\ashle\github_files\School_Projects\Class_Work\Files & Datastores\sample.csv'
with open(file_path, newline='') as csv_file:
    csv_reader = csv.DictReader(csv_file) # prints key/value pairs
    for row in csv_reader:
        print(row)

with open('sample1.csv', 'w', newline='') as csvfile:
    spam_writer = csv.writer(csvfile, delimiter=' ', quotechar= '|', quoting=csv.QUOTE_MINIMAL)
    spam_writer.writerow(['Spam', 'Lovely Spam', 'Wonderful Spam'])