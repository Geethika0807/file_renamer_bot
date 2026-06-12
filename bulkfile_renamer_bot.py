import os
folder="akshu"
files=os.listdir(folder)
count=1
for file in files:
    old_path=os.path.join(folder,file)
    new_name=f"vacation_{count}.txt"
    new_path=os.path.join(folder,new_name)
    os.rename(old_path,new_path)
    print(f"Renamed {file} to {new_name}")
    count+=1
print("All files renamed successfully")