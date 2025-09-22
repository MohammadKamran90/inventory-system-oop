import os

folder_read = os.listdir("C:/Users/Administrator/OneDrive - University of the People/Desktop/Desktop files")
print(folder_read)
folder_path = "C:/Users/Administrator/OneDrive - University of the People/Desktop/Desktop files"
sorted_files = {}
for f in folder_read:
    full_path = os.path.join(folder_path, f)
    if os.path.isfile(full_path):

        split_files = f.split(".")
        file_type = f.split(".")[-1]

        #print(split_files)
        #print(file_type)

        if file_type in sorted_files:
            sorted_files[file_type].append(f)

        else:
            sorted_files[file_type] = [f]


print(sorted_files)






