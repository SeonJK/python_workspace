##### 클래스 두개가 
class Weekpay:
    def __init__(self, name="", work_time=20, per_pay=10000):
        self.name = name 
        self.work_time=work_time
        self.per_pay=per_pay
        self.process() #클래스 내부 함수 호출시 self로 해야 한다 

    def process(self):
        self.pay = self.work_time * self.per_pay

    def output(self):
        print(f"{self.name} {self.work_time} {self.per_pay} {self.pay}")

"""
w1 = Weekpay("홍길동", 20, 20000)
w1.output()

wList = [
    Weekpay("홍길동", 20, 20000),
    Weekpay("고길동", 10, 50000),
    Weekpay("김길동", 30, 40000),
    Weekpay("이길동", 40, 20000),
    Weekpay("장길동", 20, 20000)
]

for w in wList:
    w.output()
"""

class WeekPayManager:
    
    def __init__(self):
        self.wList = [
            Weekpay("홍길동", 20, 20000),
            Weekpay("고길동", 10, 50000),
            Weekpay("김길동", 30, 40000),
            Weekpay("이길동", 40, 20000),
            Weekpay("장길동", 20, 20000)
        ]

    def append(self):
        w = Weekpay()
        w.name = input("이름 : ")
        w.work_time=int(input("근무시간 "))
        w.per_pay=int(input("시간당 급여액 "))
        w.process() 
        self.wList.append(w)

    def output(self):
        for w in self.wList:
            w.output()


###### 5명의 
# 이름 국어 영어 수학 점수 입력해서
# 총점 평균 평균에 대해서 수(90) 우(80) 미(70) 양(60) 가(60미만) 구하는 문제

# %%

class Student:
    def __init__(self, name="", kor=0, eng=0, math=0):
        self.name = name
        self.kor = kor
        self.eng = eng
        self.math = math
        self.process()

    def process(self):
        self.total = self.kor + self.eng + self.math
        self.avg = self.total / 3

        if self.avg >= 90:
            self.grade = "수"
        elif self.avg >= 80:
            self.grade = "우"
        elif self.avg >= 70:
            self.grade = "미"
        elif self.avg >= 60:
            self.grade = "양"
        else:
            self.grade = "가"

    def output(self):
        print(
            f"{self.name} {self.kor} {self.eng} {self.math} "
            f"{self.total} {self.avg:.2f} {self.grade}"
        )

class StudentManager:
    def __init__(self):
        self.students = []

    def input_students(self):
        for i in range(5):
            print(f"{i + 1}번째 학생")
            name = input("이름: ")
            kor = int(input("국어 점수: "))
            eng = int(input("영어 점수: "))
            math = int(input("수학 점수: "))
            self.students.append(Student(name, kor, eng, math))

    def output(self):
        print("이름 국어 영어 수학 총점 평균 등급")
        for student in self.students:
            student.output()


mgr = StudentManager()
mgr.input_students()
mgr.output()


# %%
