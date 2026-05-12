import os 

file_path = "C:/Users/Dell/Desktop/text.txt"

if os.path.exists(file_path):
    print(f"The Location '{file_path}' exists")

    if os.path.isfile(file_path):
        print("That is a file")
    elif os.pth.isdis(file_path):
        print("that is directory")
else:
    print("The location doesn't exist")
