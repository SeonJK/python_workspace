# %%
class Weekpay:
    name = "홍길동"
    age = 13

    # self라는 매개변수는 객체 자신의 주소값을 전달
    # 다른 언어에서는 this라고 부르고 자동으로 붙지만 파이썬은 직접 기술해야 함
    def output(self):
        print(self.name, self.age)

w1 = Weekpay()
w1.output()

# %%
class Weekpay2:
	def __init__(self):
		self.name = "홍길동"
		self.age = 13

	def output(self):
		print(self.name, self.age)

w2 = Weekpay2()
w2.output()

# %%

