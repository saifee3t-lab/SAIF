

#محمد عبد الله طلال الخوالده  ID:202304460

def read_students(filename="students.txt"):
    students = []

    try:
        open(filename, "r").close()
    except FileNotFoundError:
        open(filename, "w").close()

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")
            if len(parts) != 3:
                continue

            first_name = parts[0].strip()
            last_name  = parts[1].strip()
            grade      = int(parts[2].strip())

            students.append([first_name, last_name, grade])

    return students


def write_students(students, filename="students.txt", mode="a"):
    
    with open(filename, mode) as file:
        for student in students:
            file.write(f"{student[0]},{student[1]},{student[2]}\n")

#محمد عبد الله طلال الخوالده  ID:202304460
