# file = open("AIML-INTERNSHIP/day6/example.txt", "r+")
# print(file.read())
# file.write("\nThis is a new line added to the file.")
# file.close()    
# with open("AIML-INTERNSHIP/day6/image.png", "rb+") as f:
#     image = f.read()
#     print(image)  
try:
    file = open("AIML-INTERNSHIP/day6/sample.txt", "r") 
    print(file.read())
except Exception as e :
    print(f"Error: {e}")
finally:
    file.close()
    print("File exits,file is closed.")