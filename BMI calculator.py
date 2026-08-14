height=float(input("請輸入您的身高(公分)\n"))
weight=float(input("請輸入您的體重(公斤)\n"))

height=height/100
bmi=weight/height**2
bmi=round(bmi, 1)
print(f"您的BMI是:{bmi}")
