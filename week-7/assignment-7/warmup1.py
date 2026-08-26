with open("../data/notes.txt", "r") as file:
    for line_num, line in enumerate(file, start=1):
        clean_line = line.strip()
        print(f"Line {line_num}: {clean_line}")