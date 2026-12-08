try:
    x = int(input("정수 : ")) 
    y = int(input("정수 : "))
    z = x/y 
    print (f"x={x} y={y} z-={z}")
except ZeroDivisionError as e:
    #print(e) #에러메시지를 가져온다.
    print("0으로 나눌 수 없습니다.")
except Exception as e:
    print(f"알 수 없는 오류가 발생했습니다: {e}")
finally:
    print("이 부분은 반드시 실행된다.")
#주로 파일, 데이터베이스, 네트워크 처리등에 많이 사용한다. 
#파일, 데이터베이스, 네트워크 연결 ..... 오류발생  close 
