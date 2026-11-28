class Student:

    def __init__(self,name , age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def calculate_average(self):

       average =sum(self.marks) / len(self.marks)
       return average
    
    def get_grade(self,ave):

        if ave >= 90 and ave <= 100:
             grade ='A'
        elif ave >= 80:
             grade ='B'
        elif ave >= 70:
             grade ='C'
        elif ave >= 60:
            grade = 'D'
        else:
            grade = 'F'

        return grade 

    def display_info(self,aver,gra):
    
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")
        print(f"Average: {aver}")
        print(f"Grade: {gra}")




student1 = Student("Ayele",23, [89,44,67,89])
av = student1.calculate_average()
gr = student1.get_grade(av)
student1.display_info(av,gr)