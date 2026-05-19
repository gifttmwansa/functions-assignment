name=(input("Enter student name: "))
backend=int(input("Enter Backend marks: "))
frontend=int(input("Enter Frontend marks: "))
design=int(input("Enter Design marks: "))


def calculate_average(backend, frontend, design):
    calculate =(backend + frontend + design)/3
    return calculate

def get_grade(calculate_average):
    average= calculate_average( backend, frontend, design)
    if average>=80:
        return "A"
    elif average>=79:
        return "B"
    elif average>=69:
        return "C"
    elif average>=59:
        return "D"
    else:
        return "E" 

def create_student_report(name, backend, frontend, design, calculate_average, get_grade):
    avg = calculate_average(backend, frontend, design) 
    grade =get_grade(calculate_average) 

    report={
        "Name": name,
        "Backend":backend,
        "Frontend":frontend,
        "Design":design,
        "Average":int(calculate_average(backend, frontend, design)),
        "Final Grade":get_grade(calculate_average)
    }

    return report
student_report= create_student_report(name, backend, frontend, design, calculate_average, get_grade)

print(student_report)

                
   