
import csv


with open("AIML-INTERNSHIP/day6/student.csv", "r") as file:
    csv_reader = csv.DictReader(file)
    print("Students who passed:")

    
    for row in csv_reader:
        if row["Status"] == "Pass":
            print(row["Name"])