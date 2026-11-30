from dataclasses import dataclass,field


@dataclass
class Course:
    CourseID: str
    title: str
    teacher: object
    students: list = field(default_factory=list)


    def addStudent(self, student):
        if student not in self.students:
            self.students.append(student)
        else:
            print("Telebe Tapilmadi!")


    def removeStudent(self, student):
        if student in self.students:
            self.student.remove(student)

    def __len__(self):
        pass