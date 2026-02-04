maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

total = maths + science + english
average = total / 3

print("\nTotal:", total)
print("Average:", average)

if average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 35:
    grade = "C"
else:
    grade = "F"

if grade != "F":
    print("Result: PASS")
else:
    print("Result: FAIL")

print("Grade:", grade)
