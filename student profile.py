class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def display_info(self):
        print("Student", self.name, "scored", self.score, "points.")


student1 = Student("Aisha", 85)
student2 = Student("Omar", 92)

student1.display_info()
student2.display_info()
