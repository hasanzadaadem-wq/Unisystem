from person import person


class Teacher(person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)

        self.teacherID = teacherID
        self.salary = salary
        self.courses = []

        Teacher.teacherCount +=1


    @property
    def salary(self,salary):
        if 0 <= salary:
            return self.__salary
        else:
            print("salary cannot be neagtive!")


    @salary.getter
    def salary(self,newSalary):

        self.newSalary = newSalary


    
    

    