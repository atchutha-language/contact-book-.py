name = input("enter student name:")
maths= float(input("enter maths marks"))
science= float(input("enter science marks"))
telugu= float(input("enter telugu marks"))
english= float(input("enter english marks"))
hindi= float(input("enter hindi marks"))
social= float(input("enter social marks"))
if maths<35 or science<35 or telugu<35 or english<35 or hindi<35 or social<35:
    print("result:failed")
else:
    total=maths+science+telugu+english+hindi+social
    percentage=(total/600)*100
if percentage>=90:
    print("A+ Grade")
elif percentage>=80:
    print("A Grade")
elif percentage>=70:
    print("B+ Grade")
elif percentage>=60:
    print("B Grade")
elif percentage>=50:
    print("C Grade")
else:
    print("D Grade")
    print("percentage is:",percentage)
    print("result:passed")