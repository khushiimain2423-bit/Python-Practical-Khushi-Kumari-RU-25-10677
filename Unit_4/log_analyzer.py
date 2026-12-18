import random
from collections import Counter
from datetime import datetime, timedelta

# ---- Generate server.log (write mode) ----
levels = ["INFO", "WARNING", "ERROR"]
messages = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Service started"],
    "WARNING": ["Disk usage high", "Slow response detected", "Memory usage rising"],
    "ERROR": ["Database connection failed", "Timeout occurred", "Null pointer exception"],
}
random.seed(1)
start = datetime(2026, 12, 18, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choice(levels)
        ts = (start + timedelta(minutes=i * 7)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(messages[lvl])}\n")

# ---- Read & analyze ----
total_lines = total_words = total_chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        parts = line.split()
        total_words += len(parts)
        severity[parts[2]] += 1
        for w in parts[3:]:
            word_counter[w.lower()] += 1
top5 = word_counter.most_common(5)

# ---- Write report.txt ----
with open("report.txt", "w") as r:
    r.write("======== SERVER LOG REPORT ========\n")
    r.write(f"Total lines      : {total_lines}\n")
    r.write(f"Total words      : {total_words}\n")
    r.write(f"Total characters : {total_chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

# ---- Append audit.txt (append mode) ----
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
print("Files created: server.log, report.txt, audit.txt")