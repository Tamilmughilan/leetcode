class User:
    def __init__(self, username):
        self.username = username

    def login(self):
        print(f"{self.username} logged in.")

class Student(User):
    def submit_assignment(self):
        print(f"{self.username} submitted an assignment.")

class Instructor(User):
    def grade_assignment(self):
        print(f"{self.username} graded an assignment.")

s = Student("alice123")
i = Instructor("prof.bob")

s.login()
s.submit_assignment()

i.login()
i.grade_assignment()
