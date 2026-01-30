mark = int(input("Enter a mark: "))

if (mark < 0) | (mark > 100):
    print("Invalid marks")
elif mark >= 90:
    print("A+")
elif mark >= 80:
    print("A")
elif mark >= 70:
    print("B+")
elif mark >= 60:
    print("B")
elif mark >= 50:
    print("C")
elif mark >= 40:
    print("D")
else:
    print("E")