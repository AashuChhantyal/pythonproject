mark = int(input("Enter a mark: "))
status = input("Enter a sport quota status(y/n): ")

if mark >= 85 or (status.lower() == 'y'):
    print('Scholarship granted')
else:
    print('Not eligible')