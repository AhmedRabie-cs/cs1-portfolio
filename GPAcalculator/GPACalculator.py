#GPACalculator.py


"""This program writes a class with a constructor that accepts the course name, number of credits, and grade."""


class Course:
    def __init__(self, name, credit, grade):
        self.name = name
        self._credit = credit
        self.grade = grade
        
    @property
    def credit(self):
        return self._credit
    
    @property
    def grade(self):
        return self._grade
    
    @grade.setter
    def grade(self, grade):
        grade = grade.upper()
        
        if grade in ["A", "B", "C", "D", "F"]:
            self._grade = grade
            
        else:
            raise ValueError("Grade must be A, B, C, D, or F")
        
    def __repr__(self):
        return (f"{self.name.upper()}, {self.grade}, {self.credit} credits ")
        
    def getPoints(self):
        if self.grade == "A":
            return 4 * self.credit
        elif self.grade =="B":
            return 3 *self.credit
        elif self.grade =="C":
            return 2 *self.credit
        elif self.grade =="D":
            return 1 *self.credit
        else:
            return 0
        
def calculateGPA(courses):
    totalPoints = 0
    totalCredits = 0
    
    for course in courses:
        totalPoints += course.getPoints()
        totalCredits += course.credit
        
    return totalPoints / totalCredits

courses = []

numCourses = int(input("How many courses did you take?"))

if numCourses <= 0:
    raise ValueError("Number of course must be a positive integer")
    
for i in range(numCourses):
    name = input(f"What is the name of course {str(i+1)}?")

    grade = input("What grade did you get?")

    grade = grade.upper()

    if grade not in ["A", "B", "C", "D", "F"]:
        raise ValueError("Grade must be A, B, C, D, or F")
        
    credit = int(input(f"How many credits is course {str(i+1)}?"))

    if credit <= 0:
        raise ValueError("Credits must be a positive integer")

    course = Course(name, credit, grade)

    courses.append(course)

    print(course)

grades = [course.grade for course in courses]

gradeorder = {"A": 4, "B":3, "C":2, "D":1, "F":0}

grades.sort()
print("\nYour grades in order are:")

for grade in grades:
    print(grade)
    
gpa = calculateGPA(courses)
print(f"\n Your GPA is: {gpa:.3f}")