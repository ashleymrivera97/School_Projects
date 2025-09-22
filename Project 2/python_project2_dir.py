import os

def get_path_depth(path):
    path = os.path.normpath(path)
    return len(path.split(os.sep))

def generate_dir_report(path, report_file_path, file_size=False, hl=None):

    path_depth = get_path_depth(path)

    with open(report_file_path,'w') as file:

        for root, dirs, files in sorted(os.walk(path)):

            dir_indent = get_path_depth(root) -2 - (path_depth - 1)
            file_indent = dir_indent + 1
            root_name = os.path.basename(root)

            if root == path:
                print('+ ' + root_name)
                file.writelines('+ ' + root_name + '\n')

            else:
                print(dir_indent * '  ' + '|-+ '+ root_name)
                file.writelines(dir_indent * '  ' + '|-+ '+ root_name +'\n')

            for file_name in sorted(files):
                root_name, ext = os.path.splitext(file_name)
                ext = ext[1:]
                if hl != None and hl == ext:
                    print(file_indent * '  ' + '|-- ' + file_name + ' <--')
                    file.writelines(file_indent * '  ' + '|-- ' + file_name + ' <--' + '\n')
                else:
                    print(file_indent * '  ' + '|-- ' + file_name)
                    file.writelines(file_indent * '  ' + '|-- ' + file_name + '\n')

#generate_dir_report('.','file_path.txt', file_size=True, hl='.py')

# ----------------------------------------------------------------------------------------------------------------- #

def generate_dir_report_num_files(path, report_file_path, show_files=True, num_files=False, file_size=False):
    path_depth = get_path_depth(path)
    
    with open(report_file_path,'w') as file:

        for root, dirs, files in sorted(os.walk(path)):

            dir_indent = get_path_depth(root) -2 - (path_depth - 1)
            file_indent = dir_indent + 1
            file_count = len(files)

            if root == path:
                if num_files:
                    print('+ ' + os.path.basename(root))
                    file.writelines('+ ' + os.path.basename(root) + f' ({file_count} files)' + '\n')
                else:
                    print('+ ' + os.path.basename(root))
                    file.writelines('+ ' + os.path.basename(root) + '\n')                    

            else:
                if num_files:
                    print(dir_indent*'  ' + '|-+ '+ os.path.basename(root) + f' ({file_count} files)')
                    file.writelines(dir_indent*'  ' + '|-+ '+ os.path.basename(root) + f' ({file_count} files)'+'\n')
                else:
                    print(dir_indent*'  ' + '|-+ '+ os.path.basename(root))
                    file.writelines(dir_indent*'  ' + '|-+ '+ os.path.basename(root) +'\n')                    
                
            if show_files:
                for file_name in sorted(files):
                    if file_size == True:
                        f = os.path.join(root,file_name)
                        size = os.path.getsize(f)
                        file.writelines(file_indent*'  ' + '|-- ' + file_name + f' ({size} bytes)'+ '\n')
                    else:
                        print(file_indent*'  ' + '|-- ' + file_name)
                        file.writelines(file_indent*'  ' + '|-- ' + file_name + '\n')                        

generate_dir_report_num_files('.','file_path.txt', file_size=True)



