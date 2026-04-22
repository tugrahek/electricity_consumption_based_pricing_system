print ("hello world")
LAB_RATIO = 0.2
MIDTERM_RATIO = 0.3
FINAL_EXAM_RATIO = 0.5

std_id = input("Enter your student id: ") 
name_surname = input ("Enter your name and surname:" )
lab_grade = int(input ("Enter your lab grade: "))
midterm_grade = int(input("Enter your midterm grade: "))
final_exam_grade = int(input("Enter your final exam grade: "))

#term_grade  =   lab_grade*LAB_RATIO + midterm_grade*MIDTERM_RATIO + final_exam_grade*FINAL_EXAM_RATIO
#term_grade  = round(lab_grade*LAB_RATIO + midterm_grade*MIDTERM_RATIO + final_exam_grade*FINAL_EXAM_RATIO)
term_grade  = round(lab_grade*LAB_RATIO + midterm_grade*MIDTERM_RATIO + final_exam_grade*FINAL_EXAM_RATIO,0)

print(f"All information about the student named{name_surname} ")  
print(f"Lab grade :{lab_grade}")
print(f"Midretm grade: {midterm_grade}")
print(f" Final exam grade: {final_exam_grade}")
print(f"Term grade{term_grade}")
