import os

for root, dirs, files in sorted(os.walk('.')):
    for file_name in sorted(files):
        f = os.path.join(root,file_name)
        print(os.path.getsize(f))

