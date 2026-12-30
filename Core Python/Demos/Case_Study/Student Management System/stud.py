
# Requirements:
# 1. प्रत्येक Student चे नाव आणि marks वेगळे असावेत.
# 2. College name सर्वांसाठी common असावे.
# 3. Total students मोजण्यासाठी Class Variable वापर.
# 4. Average marks calculate करण्यासाठी Static Method वापर.
# 5. Student ची माहिती display कर.
# Concepts: Static Variable, Static Method, Class Method, Instance Variable.
# Level 2 – Hard
# Q3. Employee Salary System
# एक Abstract Class Employee तयार कर.


# Requirements:
# 1. Book ID, Book Name, Author.
# 2. Books ची available quantity ठेव.
# 3. Book issue करण्यासाठी method.
# 4. Book return करण्यासाठी method.
# 5. Available quantity शून्य असेल तर book issue होता कामा नये.
# 6. Book ची माहिती दाखव.
# Concepts: Encapsulation, Constructor, Methods, Conditions.
# Level 3 – Advanced
# Q5. Online Shopping System
# एक Abstract Class Product तयार कर.

# Requirements:
# 1. Product ID, Name, Price.
# 2. calculate_discount() Abstract Method.
# 3. Electronics आणि Clothing Child Classes.
# 4. Electronics ला 10% Discount.
# 5. Clothing ला 20% Discount.
# 6. Final price calculate कर.
# 7. Cart मध्ये अनेक Products add करता आले पाहिजेत.
# Concepts: Abstraction, Inheritance, Polymorphism, Encapsulation.
# Q6. Hospital Management System
# Requirements:
# 1. Person ही Parent Class तयार कर.
# 2. Doctor आणि Patient Child Classes तयार कर.
# 3. Doctor चे specialization आणि Patient चे disease वेगळे असावे.
# 4. प्रत्येकाची माहिती display कर.
# 5. Hospital नावाचा Static Variable ठेव.
# 6. सर्व Patients ची संख्या मोजण्यासाठी Class Variable वापर.
# Concepts: Multilevel/Hierarchical Inheritance, Static Variable, Polymorphism.












class Student:
    college="RBNB"
    total_students=0
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.total_students+=1
        

    def __str__(self):
        return f'Student Details \nStudents Name: {self.name}\nStudents Marks: {self.marks} \nTotal Students: {Student.total_students}'
    @staticmethod
    def Cal(marks):
        if marks==[]:
            print("No marks available to calculate")
        else:
            total_marks=sum(marks)
            Avg=total_marks/len(marks)
            print(f'Avaerage marks are :{Avg}')

s1=Student("Aarti",90)
s2=Student("Ashwini",70)
s3=Student("Vaishaa",80)
print(s1,s2,s3)
Student.Cal([s1.marks, s2.marks, s3.marks])
    

    

    