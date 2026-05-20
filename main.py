class Univer:
    def __init__(self, name, student_count):
        self.name = name
        self.__student_count = student_count

    @property
    def student_count(self):
        return self.__student_count


    @student_count.setter
    def student_count(self, new_student):
        self.__student_count = new_student


u1 = Univer('TATU', 12000)

res = u1.student_count
print(res)

u1.student_count = 15000
print(u1.student_count)
