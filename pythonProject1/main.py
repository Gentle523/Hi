class humanoid:
    height=130
    satiety=50
class Student(humanoid):
    height=180
    satiety=0
class Teacher(humanoid):
    height=200
    satiety=100
Nick=humanoid()
Richard=Student()
Bob=Teacher()
print(Nick.height)
print(Richard.height)
print(Bob.height)
print(Bob.satiety)
print(Richard.satiety)
print(Nick.satiety)