# Program Name: Assignment2.py
# Course: IT3883/Section W01
# Student Name: Kenyatta White
# Assignment Number: 2
# Due Date: 10/02/2026

# Purpose: this program will read a file of student records where each line
#has a name followed by 6 scores. The program calculates the student's average and
#displays the student's name and average
# resources used to complete the assignment: Module 2-1 and 2-2 slides.
# https://www.geeksforgeeks.org/python/python-oops-concepts/#google_vignette


# making an object for each student

class Student:
    #set up a new student with their name and their list of scores
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores
    #return this student's average
    def get_average(self):
        total = 0
        for score in self.scores:
            total = total + int(score)
        return total / len(self.scores)

    #how the student should look when it gets printed
    def __str__(self):
        return self.name + " " + "{:.2f}".format(self.get_average())
#a list to hold all of the Student objects
student_list = []

input_file = open("Assignment2input.txt", "r")
contents = input_file.read()          # read the whole file in as one string
input_file.close()

#break the big string into separate lines
lines = contents.split("\n")
for line in lines:
    fields = line.split()             # split a line into its fields
    if len(fields) > 0:               # make sure it was not an empty line
        a_student = Student(fields[0], fields[1:])
        student_list.append(a_student)
#sort the students by the average their method gives back, highest first
student_list.sort(key=lambda s: s.get_average(), reverse=True)

#printing a Student runs the __str__ method we wrote above
for s in student_list:
    print(s)