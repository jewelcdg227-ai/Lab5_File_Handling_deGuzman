#1
from pathlib import Path
import csv

student_id = "2025-0805"

folder = Path.home() / "Documents" / "deGuzman_Activity_5"

results = []

txt_files = list(folder.glob("*.txt"))

for file in txt_files:
    text = file.read_text()

    lines = [line for line in text.splitlines() if line.strip() != ""]
    words = text.split()
    characters = len(text)

    num_lines = len(lines)
    num_words = len(words)

    words_per_line = num_words / num_lines if num_lines else 0
    chars_per_word = characters / num_words if num_words else 0

    results.append([
        file.name,
        num_lines,
        num_words,
        characters,
        round(words_per_line, 2),
        round(chars_per_word, 2)
    ])

results.sort(key=lambda x: x[4], reverse=True)

print("Filename | Lines | Words | Characters | Words/Line | Chars/Word")
for r in results:
    print(r)

csv_path = folder / "content_summary.csv"
with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Filename", "Lines", "Words", "Characters", "Words/Line", "Chars/Word"])
    writer.writerows(results)

print(f"\nSummary saved to: {csv_path}")


#2
from pathlib import Path
import string
from collections import Counter

student_id = "2025-0805"

folder = Path.home() / "Documents" / "deGuzman_Activity_5"

stopwords = {"the", "is", "and", "to", "a", "of", "in"}

all_words = []

for file in folder.glob("*.txt"):
    text = file.read_text().lower()

    for p in string.punctuation:
        text = text.replace(p, "")

    words = text.split()

    filtered = [w for w in words if w not in stopwords]

    all_words.extend(filtered)

counter = Counter(all_words)

print("Most common words:")
for word, count in counter.most_common(10):
    print(word, count)


#3
from pathlib import Path
from datetime import datetime
import shutil

student_id = "2025-0805"
student_name = "Jewel de Guzman"

base = Path.home() / "Documents" / "deGuzman_Activity_5"

file_to_backup = base / f"intro_{student_id}.txt"

backup_dir = base / f"backup_{student_id}"
backup_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

backup_file = backup_dir / f"{file_to_backup.stem}_{timestamp}.txt"

shutil.copy(file_to_backup, backup_file)

log_file = backup_dir / f"backup_log_{student_id}.txt"

with open(log_file, "a") as log:
    log.write(f"Student: {student_name} ({student_id})\n")
    log.write(f"Original: {file_to_backup.name}\n")
    log.write(f"Backup: {backup_file.name}\n")
    log.write(f"Time: {timestamp}\n")
    log.write(f"Size: {file_to_backup.stat().st_size} bytes\n")
    log.write("-" * 30 + "\n")

print(f"Backup completed for {student_id} ({student_name})")
print(f"File saved as: {backup_file.name}")
print(f"Log updated at: {backup_dir}")