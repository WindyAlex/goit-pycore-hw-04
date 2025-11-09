def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    id, name, age = line.split(",")
                    cats.append({
                        "id": id,
                        "name": name,
                        "age": age
                    })
                except ValueError:
                    print(f"Wrong line: {line}")
                    continue
            return cats
        
    except FileNotFoundError:
        print("File not found")
        return[]
    except Exception:
        print(f"Error: {Exception}")
        return []
    
cats_info = get_cats_info("task2/cats.txt")
print(cats_info)