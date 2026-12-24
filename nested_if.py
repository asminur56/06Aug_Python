a=int(input("Enter marks for subject 1: "))
b=int(input("Enter marks for subject 2: "))
c=int(input("Enter marks for subject 3: "))
d=int(input("Enter marks for subject 4: "))
e=int(input("Enter marks for subject 5: "))

if a>=40 and b>=40 and c>=40 and d>=40 and e>=40:
    total=a+b+c+d+e
    percentage=total/5

    print("Total marks:", total)
    print("Percentage:", percentage)

    if percentage>=90:
     print("Grade: A")
    elif percentage>=80:
     print("Grade: B")
    elif percentage>=70:
     print("Grade: C")
    elif percentage>=60:
     print("Grade: D")
    elif percentage>=40:
     print("Grade: E")
else:
    print("Result: FAIL")