#정수를 하나를 입력받아서 양수일 경우에 본래의 값에 *5를 해서 출력해아
n = int(input("정수 : "))
if n>0:
    n=n*5
print(n)

#양수이면 양수라고 출력하고 음수나 0이면 양수아님 
if n>0:
    print("양수")
else:
    print("양수 아님")

#양수이면 양수 0  음수
if n>0:
    print("양수")
elif n==0:
    print("0")
else:
    print("음수") 

#문제1. 주급계산 :이름, 근무시간, 시간당급여액, 추가수당 :근무시간이 20시간을 초과하면 
#               시간당급여액에 50%를 가산한다
#   이름 근무시간 시간당급여   기본금액  수당   총액  
#  홍길동  30     10000     300000  50000  350000
# %%
name = input("이름: ")
time = int(input("근무시간: "))
price = int(input("시간당급여액: "))
extra_price = 0

basic_price = time * price

if time > 20:
    extra_price = int((time - 20) * (price*0.5))

total = basic_price + extra_price

print("이름\t근무시간\t시간당급여\t기본금액\t수당\t총액")
print(f"{name}\t{time}\t{price}\t{basic_price}\t{extra_price}\t{total}")








# %%
