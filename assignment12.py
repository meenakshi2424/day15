class College:
    college_name = "CSIBER"

    def __init__(self, student_name):
        self.student_name = student_name
    def change_college_name(cla, new_name):
        cla.college_name = new_name

s1 = College("Meenu")
s2 = College("Allu")

print("Before changing college name:")
print(s1.student_name, "-", s1.college_name)
print(s2.student_name, "-", s2.college_name)

College.change_college_name("ACS")

print("\nAfter changing college name:")
print(s1.student_name, "-", s1.college_name)
print(s2.student_name, "-", s2.college_name)