import math
import re

# פתיחת קובץ ה-PDB
file1 = open("Data/3W8W.pdb", "r")

# חילוץ קואורדינטות x, y, z של כל אטום בשרשרת A באמצעות ביטוי רגולרי
def format_input_regex(input_file):
    atom_positions = []
    pattern = re.compile(r'^ATOM\s+\d+\s+\S+\s+\S+\s+A\s+\d+\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)')
    for line in input_file:
        match = pattern.match(line)
        if match:
            x = float(match.group(1))
            y = float(match.group(2))
            z = float(match.group(3))
            atom_positions.append((x, y, z))
    return atom_positions

# חישוב מרחק אוקלידי בין שני אטומים במרחב תלת מימדי
def calculate_distance(atom1, atom2):
    dx = atom1[0] - atom2[0]
    dy = atom1[1] - atom2[1]
    dz = atom1[2] - atom2[2]
    return math.sqrt(dx * dx + dy * dy + dz * dz)

# מציאת המרחק המקסימלי בין כל זוג אטומים
def find_maximum(atom_positions):
    max_distance = 0.0
    for i in range(len(atom_positions)):
        for j in range(i + 1, len(atom_positions)):
            distance = calculate_distance(atom_positions[i], atom_positions[j])
            if distance > max_distance:
                max_distance = distance
    return max_distance


# קריאת הנתונים וחישוב המרחק המקסימלי
atom_positions = format_input_regex(file1)
file1.close()

max_distance = find_maximum(atom_positions)

# שמירת התוצאה לקובץ
with open("Result/max_distance.txt", "w") as result_file:
    result_file.write(f"The maximum distance between any two atoms in chain A of 3W8W is: {max_distance:.3f} Angstroms.\n")

