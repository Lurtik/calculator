import sys
import csv
import math 

#open first file, read th file
with open(sys.argv[1]) as file1:
    rows1 = list(csv.DictReader(file1))

#open second file, read the file
with open(sys.argv[2]) as file2:
    rows2 = list(csv.DictReader(file2))

#compare lenghts of both file
if (l1 := len(rows1)) != (l2 := len(rows2)):
    print(f"Different number of rows: {l1} and {l2}")
    sys.exit(1)

#compare rows
for i, (row1, row2) in enumerate(zip(rows1, rows2), start=1):
    #compare status and error_code
    for field in ["status", "error_code"]:
        if row1[field] != row2[field]:
            print(f"Difference in row {i} field {field}")
            sys.exit(1)

    result1 = row1["result"]
    result2 = row2["result"]

    if result1 == "" and result2 == "":
        continue

    if result1 == "" or result2 == "":
        print(f"Difference in row {i}, field 'result'")
        sys.exit(1)

    if not math.isclose(float(result1), float(result2), rel_tol=1e-9, abs_tol=1e-9):
        print(f"Difference in row {i}, field 'result'")
        sys.exit(1)

#everything matches
print("All rows match!")