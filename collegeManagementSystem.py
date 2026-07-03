class Person:
    college_name = "CSIBER"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("College:",self.college_name)

class Student(Person):
    def __init__(self,name,age,roll_no,course):
        Person.__init__(self,name,age)
        self.roll_no = roll_no
        self.course = course

    def display(self):
        print("\n----Student----")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Roll No:",self.roll_no)
        print("Course:",self.course)
        print("College:",Person.college_name)

class Teacher(Person):
    def __init__(self,name,age,subject):
        Person.__init__(self,name,age)
        self.subject = subject

    def display(self):
        print("\n----Teacher----")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Subject:",self.subject)
        print("College",Person.college_name)

class Principal(Person):
    def __init__(self,name,age,experience):
        Person.__init__(self,name,age)
        self.experience = experience

    def display(self):
        print("\n----Principal----")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Experience:",self.experience, "Yrars" )
        print("College:",Person.college_name)

s1 = Student("Meenakshi",20,10,"Msc")
t1 = Teacher("Salokhe Sonali",40,"Python")
p1 = Principal("R.K.Tailor",50,25)


People = [s1,t1,p1]

for person in People:

    person.display()
