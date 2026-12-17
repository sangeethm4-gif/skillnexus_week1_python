def calculate_grade(avg):
    if avg>=90:
        return "A GRADE"
    elif avg>=75:
        return "B GRADE"
    elif avg>=60:
        return "C GRADE"
    elif avg>=40:
        return "D GRADE"
    else:
        return "FAIL"

m1=float(input("Enter mark for subject 1:"))
m2=float(input("Enter mark for subject 2:"))
m3=float(input("Enter mark for subject 3:"))
m4=float(input("Enter mark for subject 4:"))
m5=float(input("Enter mark for subject 5:"))

total=m1+m2+m3+m4+m5

avg=total/5

print("Total marks:",total)
print("Average:",avg)
print("Grade:",calculate_grade(avg))
