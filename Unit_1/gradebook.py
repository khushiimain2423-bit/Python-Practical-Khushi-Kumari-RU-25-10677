def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

n = int(input("Number of students: "))
students = []
for i in range(n):
    roll = int(input(f"\nStudent {i+1} roll no: "))
    name = input("Name: ")
    marks = tuple(int(input(f"  Marks in subject {j+1} (0-100): ")) for j in range(4))
    students.append((roll, name, marks))
students = tuple(students)                      # nested tuple of tuples

results = []
for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    results.append((roll, name, total, pct, grade(pct)))

print("\n" + "=" * 62)
print(f"{'Roll':<6}{'Name':<15}{'Total':>7}{'Percent':>10}{'Grade':>7}")
print("=" * 62)
for roll, name, total, pct, g in results:
    print(f"{roll:<6}{name:<15}{total:>7}{pct:>9.2f}%{g:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

subject_marks = list(zip(*[s[2] for s in students]))
for i, col in enumerate(subject_marks, 1):
    print(f"Subject {i} average: {sum(col)/len(col):.2f}")

passed_all = sum(1 for s in students if all(m >= 40 for m in s[2]))
print("Students passing all subjects:", passed_all)

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRanked list:")
for rank, name in enumerate(ranked, 1):
    print(f"  {rank}. {name}")