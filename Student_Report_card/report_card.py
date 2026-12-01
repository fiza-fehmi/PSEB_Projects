SUBJECTS =("English", "Maths", "Computer")
print(f"SUBJECTS = {SUBJECTS}")
def get_marks(subjects):
    while True:
        marks= int(input(f"Enter {subjects} marks: "))
        if marks<0 or marks>100:
            print("Invalid marks")
        else:
            return marks

def calculate_result(marks):
    total = sum(marks)
    percentage = round(total/300*100 ,2)
    grade =""
    if percentage>80:
        grade="A"
    elif percentage>70 and percentage<80:
        grade="B"
    elif percentage>60 and percentage<70:
        grade ="C"
    elif percentage>50 and percentage<60:
        grade ="D"
    else:
        grade ="F"
    return (total ,percentage ,grade)


