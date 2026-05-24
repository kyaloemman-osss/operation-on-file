#create anew file
new_file=open('new_file.txt','w')
new_file.close()
#check if file exists
import os
print("checking if my_file exists or not...")
if os.path.exists("my_file.txt"):
    print("File exists")
else:
    print("File does not exist")
#creat a new if file does not exist
my_file=open('my_file.txt','w')
my_file.write("my name is collins and i want to be a software developer")
my_file.close()
#delete file named my_file
os.remove("my_file.txt")