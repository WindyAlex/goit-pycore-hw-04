def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        salaries = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                name, salary = line.split(",")
                salaries.append(float(salary))
            except ValueError:
                print(f"Wrong line: {line}")
                continue

        if not salaries:
            return (0, 0)
        
        total = sum(salaries)
        average = total / len(salaries)
        return (total, average)
    
    except FileNotFoundError:
        print("File not found")
        return (0, 0)
    except Exception:
        print(f"Error: {Exception}")
        return (0, 0)
    

total, average = total_salary("task1/salary.txt")
print(f"Total salary: {total}\nAverage salary: {average}")