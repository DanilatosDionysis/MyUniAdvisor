#!/usr/bin/env python3
"""Generate a reproducible synthetic student dataset and Pearson correlations."""

import argparse
import csv
import math
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
STUDENT_COUNT = 500
SEED = 20261210
GRADE_LABELS = ("Failed", "Medium", "Good", "Excellent")
GRADE_CODES = {label: index + 1 for index, label in enumerate(GRADE_LABELS)}


def course(name, semester, category, track="", availability="Available"):
    return {
        "name": name,
        "semester": semester,
        "category": category,
        "track": track,
        "availability": availability,
    }


COURSES = [
    course("Εισαγωγή στη Διοίκηση Επιχειρήσεων", 1, "Obligatory"),
    course("Εισαγωγή στην Οικονομική Ανάλυση Ι", 1, "Obligatory"),
    course("Εισαγωγή στην Πληροφορική", 1, "Obligatory"),
    course("Εισαγωγή στο Μάρκετινγκ", 1, "Obligatory"),
    course("Ψυχολογία", 1, "Obligatory"),
    course("Ξένη Γλώσσα I", 1, "Obligatory language"),
    course("Εισαγωγή στην Επικοινωνία", 2, "Obligatory"),
    course("Εισαγωγή στην Οικονομική Ανάλυση ΙΙ", 2, "Obligatory"),
    course("Ποσοτικές Μέθοδοι Ι", 2, "Obligatory"),
    course("Συμπεριφορά Καταναλωτή", 2, "Obligatory"),
    course("Ψηφιακή Επικοινωνία", 2, "Obligatory"),
    course("Ξένη Γλώσσα II", 2, "Obligatory language"),
    course("Διαφήμιση και Επικοινωνία", 3, "Obligatory"),
    course("Έρευνα Μάρκετινγκ", 3, "Obligatory"),
    course("Λήψη Επιχειρηματικών Αποφάσεων", 3, "Obligatory"),
    course("Λογιστική Ι", 3, "Obligatory"),
    course("Ποσοτικές Μέθοδοι ΙΙ", 3, "Obligatory"),
    course("Ξένη Γλώσσα III", 3, "Obligatory language"),
    course("Διοίκηση Ανθρώπινου Δυναμικού", 4, "Obligatory"),
    course("Διοίκηση Πωλήσεων", 4, "Obligatory"),
    course("Λογιστική ΙΙ", 4, "Obligatory"),
    course("Οργανωσιακή Συμπεριφορά", 4, "Obligatory"),
    course("Χρηματοδοτική Διοίκηση Ι", 4, "Obligatory"),
    course("Ξένη Γλώσσα IV", 4, "Obligatory language"),
    course("Εταιρική Επικοινωνιακή Στρατηγική", 5, "Obligatory"),
    course("Εταιρική Ηθική και Υπευθυνότητα", 5, "Obligatory"),
    course("Μάρκετινγκ Υπηρεσιών", 5, "Obligatory"),
    course("Οικονομική των Επιχειρήσεων", 5, "Obligatory"),
    course("Πληροφοριακά Συστήματα Διοίκησης", 5, "Obligatory"),
    course("Ξένη Γλώσσα V", 5, "Obligatory language"),
    course("Δίκτυα Διανομής και Logistics", 6, "Obligatory"),
    course("Επιχειρησιακή Στρατηγική & Στρατηγικό Μάρκετινγκ", 6, "Obligatory"),
    course("Πολιτική Προϊόντος", 6, "Obligatory"),
    course("Τιμολογιακή Στρατηγική", 6, "Obligatory"),
    course("Ψηφιακό Μάρκετινγκ", 6, "Obligatory"),
    course("Διεθνές Μάρκετινγκ", 7, "Specialization", "Διεθνής Επιχειρηματικότητα και Καινοτομία"),
    course("Διοίκηση Καινοτομίας", 7, "Specialization", "Διεθνής Επιχειρηματικότητα και Καινοτομία"),
    course("Διοίκηση Αλλαγών στην Ψηφιακή Εποχή", 7, "Specialization", "Διοίκηση Επιχειρήσεων & Ανθρώπινου Δυναμικού"),
    course("Συμβουλευτική των Επιχειρήσεων", 7, "Specialization", "Διοίκηση Επιχειρήσεων & Ανθρώπινου Δυναμικού"),
    course("Αναλυτική Διαδικτύου", 7, "Specialization", "Επιχειρησιακή Αναλυτική; Ψηφιακό Μάρκετινγκ"),
    course("Αναλυτική Μάρκετινγκ", 7, "Specialization", "Επιχειρησιακή Αναλυτική"),
    course("Σχεδιασμός και Ανάπτυξη Διαδικτυακών Εφαρμογών", 7, "Specialization", "Ψηφιακό Μάρκετινγκ"),
    course("Επιχειρηματικότητα", 8, "Specialization", "Διεθνής Επιχειρηματικότητα και Καινοτομία"),
    course("Ψηφιακό Εμπόριο", 8, "Specialization", "Διεθνής Επιχειρηματικότητα και Καινοτομία; Ψηφιακό Μάρκετινγκ"),
    course("Ηγεσία και Ανάπτυξη Προσωπικών Δεξιοτήτων", 8, "Specialization", "Διοίκηση Επιχειρήσεων & Ανθρώπινου Δυναμικού"),
    course("Θετική Οργανωσιακή Παιδεία", 8, "Specialization", "Διοίκηση Επιχειρήσεων & Ανθρώπινου Δυναμικού"),
    course("Ποσοτικά Μοντέλα Μάρκετινγκ", 8, "Specialization", "Επιχειρησιακή Αναλυτική"),
    course("Σχεδιασμός και Ανάλυση Προωθητικών Ενεργειών", 8, "Specialization", "Επιχειρησιακή Αναλυτική"),
    course("Πολυκαναλικό Μάρκετινγκ και Εμπειρία Πελάτη", 8, "Specialization", "Ψηφιακό Μάρκετινγκ"),
]

ELECTIVES = [
    ("Ανάλυση Κοινωνικών Δικτύων", 7, "Not offered"),
    ("Ανάπτυξη και Σχεδίαση Κινητών Εφαρμογών", 7, "Not offered"),
    ("Αρχές Κοινωνιολογίας", 7, "Not offered"),
    ("Βάσεις Δεδομένων", 7, "In catalog"),
    ("Βιομηχανικό (Β2Β) Μάρκετινγκ", 7, "In catalog"),
    ("Γενικά Μαθηματικά για τη Διοίκηση Επιχειρήσεων", 7, "Not offered"),
    ("Δημόσια Οικονομική Ι", 7, "In catalog"),
    ("Δημόσιες Σχέσεις και Διαχείριση Κρίσεων", 7, "In catalog"),
    ("Διαπολιτισμική Επικοινωνία και Διοίκηση Επιχειρήσεων", 7, "In catalog"),
    ("Διοίκηση Διεθνών Επιχειρήσεων", 7, "In catalog"),
    ("Διοίκηση Έργων και Προγραμμάτων", 7, "In catalog"),
    ("Εισαγωγή στον Προγραμματισμό με R", 7, "In catalog"),
    ("Εισαγωγή στον Προγραμματισμό Υπολογιστών", 7, "In catalog"),
    ("Εκπόνηση Εργασίας", 7, "In catalog"),
    ("Επιχειρησιακή Αναλυτική και Τεχνολογίες Λήψης Αποφάσεων", 7, "In catalog"),
    ("Θέματα Επιχειρησιακής Στρατηγικής", 7, "In catalog"),
    ("Θεωρία Παιγνίων και Αβεβαιότητας", 7, "In catalog"),
    ("Μάρκετινγκ Αγροτικών Προϊόντων και Τροφίμων", 7, "In catalog"),
    ("Μάρκετινγκ Λιανικού και Χονδρικού Εμπορίου", 7, "In catalog"),
    ("Πρακτική Άσκηση", 7, "In catalog"),
    ("Σχεδιασμός Δημιουργικού και Διαφημιστικών Μηνυμάτων", 7, "In catalog"),
    ("Χρηματοδοτική Διοίκηση ΙΙ", 7, "In catalog"),
    ("Ψηφιακό Εκπαιδευτικό Υλικό", 7, "In catalog"),
    ("Αγορές Χρήματος και Κεφαλαίου", 8, "In catalog"),
    ("Ανάλυση και Μοντελοποίηση Διαδικασιών και Συστημάτων", 8, "In catalog"),
    ("Απασχολησιμότητα στην Ψηφιακή Εποχή", 8, "In catalog"),
    ("Διαπραγματεύσεις", 8, "In catalog"),
    ("Διαχείριση Ψηφιακού Περιεχομένου και Επικοινωνίας Ανθρώπου-Υπολογιστή", 8, "In catalog"),
    ("Διεθνής Οικονομική", 8, "In catalog"),
    ("Διοίκηση Παραγωγής και Υπηρεσιών", 8, "In catalog"),
    ("Διοίκηση Σχέσεων Πελατών (CRM)", 8, "In catalog"),
    ("Ειδικά Θέματα Ανάπτυξης Ψηφιακών Προϊόντων και Υπηρεσιών", 8, "In catalog"),
    ("Εκπόνηση Εργασίας", 8, "In catalog"),
    ("Εμπορικό και Εταιρικό Δίκαιο", 8, "In catalog"),
    ("Ευρωπαϊκό Δίκαιο", 8, "In catalog"),
    ("Μάρκετινγκ Κοινωνικών Επιχειρήσεων και μη Κερδοσκοπικών Οργανισμών", 8, "In catalog"),
    ("Ξένη Γλώσσα VI", 8, "In catalog"),
    ("Οικονομική του Περιβάλλοντος και των Φυσικών Πόρων", 8, "In catalog"),
    ("Πρακτική Άσκηση", 8, "In catalog"),
    ("Προγραμματισμός Ι", 8, "In catalog"),
    ("Προγραμματισμός Υπολογιστών με JAVA", 8, "In catalog"),
    ("Σχεδιασμός και Ανάπτυξη Προϊόντων", 8, "In catalog"),
    ("Τουριστικό Μάρκετινγκ", 8, "In catalog"),
    ("Υπολογιστικά Συστήματα και Σύγχρονες Τεχνολογικές Τάσεις", 8, "In catalog"),
]

for name, semester, availability in ELECTIVES:
    existing = next((item for item in COURSES if item["name"] == name), None)
    if existing:
        existing["semester"] = min(existing["semester"], semester)
        existing["category"] = "Elective"
        existing["availability"] = availability
        existing["also_semesters"] = sorted(set(existing.get("also_semesters", [])) | {semester})
    else:
        COURSES.append(course(name, semester, "Elective", availability=availability))

TRACKS = (
    "Διεθνής Επιχειρηματικότητα και Καινοτομία",
    "Διοίκηση Επιχειρήσεων & Ανθρώπινου Δυναμικού",
    "Επιχειρησιακή Αναλυτική",
    "Ψηφιακό Μάρκετινγκ",
)


def grade_for(rng, ability, difficulty):
    score = max(0.0, min(10.0, 6.25 + ability - difficulty + rng.gauss(0, 1.8)))
    if score < 5:
        return "Failed", score
    if score < 6.5:
        return "Medium", score
    if score < 8.5:
        return "Good", score
    return "Excellent", score


def max_semester(start_year, rng):
    elapsed = min(8, (2027 - start_year) * 2)
    if elapsed > 1 and rng.random() < 0.22:
        elapsed -= rng.randint(1, min(2, elapsed - 1))
    return max(1, elapsed)


def generate_students(rng, student_count):
    rows = []
    elective_selections = {
        semester: [
            item for item in COURSES
            if item["category"] == "Elective"
            and semester in [item["semester"], *item.get("also_semesters", [])]
            and item["availability"] != "Not offered"
        ]
        for semester in (7, 8)
    }
    for student_number in range(1, student_count + 1):
        start_year = rng.randint(2016, 2026)
        last_semester = max_semester(start_year, rng)
        ability = rng.gauss(0, 1.25)
        track = rng.choice(TRACKS)
        selected_electives = {
            item["name"]
            for semester, pool in elective_selections.items()
            if last_semester >= semester
            for item in rng.sample(pool, min(2, len(pool)))
        }
        row = {
            "student_id": f"S{student_number:04d}",
            "department": "Τμήμα Μάρκετινγκ και Επικοινωνίας",
            "starting_year": start_year,
            "study_year": min(4, (last_semester + 1) // 2),
            "specialization": track if last_semester >= 7 else "",
        }
        scores = []
        for item in COURSES:
            grade = "Not-tested"
            attempts = ""
            semesters = [item["semester"], *item.get("also_semesters", [])]
            semester = min(semesters)
            if item["category"] == "Specialization" and track not in item["track"].split("; "):
                continue
            if item["category"] == "Elective" and item["availability"] == "Not offered":
                continue
            if semester > last_semester:
                continue
            if item["category"] == "Elective" and item["name"] not in selected_electives:
                continue
            if item["category"] == "Obligatory language" and rng.random() < 0.12:
                continue
            if rng.random() > (0.78 if item["category"] == "Elective" else 0.93):
                continue
            difficulty = rng.uniform(-0.7, 0.7)
            grade, score = grade_for(rng, ability, difficulty)
            attempts = rng.randint(2, 3) if grade == "Failed" else rng.choices((1, 2), weights=(0.88, 0.12))[0]
            scores.append(score)
            row[f"grade__{item['name']}"] = grade
            row[f"exam_attempts__{item['name']}"] = attempts
        # Keep every course in every row, including courses not yet taken.
        for item in COURSES:
            row.setdefault(f"grade__{item['name']}", "Not-tested")
            row.setdefault(f"exam_attempts__{item['name']}", "")
        row["GPA"] = round(max(0.0, min(10.0, (sum(scores) / len(scores) if scores else 5.5) + rng.gauss(0, 0.55))), 2)
        rows.append(row)
    return rows


def pearson(left, right):
    pairs = [(x, y) for x, y in zip(left, right) if x is not None and y is not None]
    if len(pairs) < 2:
        return ""
    xs, ys = zip(*pairs)
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in pairs)
    sum_x = sum((x - mean_x) ** 2 for x in xs)
    sum_y = sum((y - mean_y) ** 2 for y in ys)
    denominator = math.sqrt(sum_x * sum_y)
    if denominator == 0:
        return ""
    return round(numerator / denominator, 4)


def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=headers, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=SEED, help="Random seed for reproducibility")
    parser.add_argument("--students", type=int, default=STUDENT_COUNT, help="Number of synthetic students")
    args = parser.parse_args()
    if args.students < 2:
        parser.error("--students must be at least 2")

    rng = random.Random(args.seed)
    students = generate_students(rng, args.students)

    DATA_DIR.mkdir(exist_ok=True)
    course_names = [item["name"] for item in COURSES]
    student_headers = [
        "student_id",
        "department",
        "starting_year",
        "study_year",
        "GPA",
        "specialization",
    ]
    for name in course_names:
        student_headers.extend((f"grade__{name}", f"exam_attempts__{name}"))
    write_csv(DATA_DIR / "synthetic_students.csv", student_headers, students)

    catalog_rows = []
    for item in COURSES:
        catalog_rows.append({
            "course": item["name"],
            "semester": item["semester"],
            "also_semesters": "; ".join(map(str, item.get("also_semesters", []))),
            "category": item["category"],
            "specialization": item["track"],
            "availability_2026_27": item["availability"],
        })
    write_csv(
        DATA_DIR / "course_catalog.csv",
        ["course", "semester", "also_semesters", "category", "specialization", "availability_2026_27"],
        catalog_rows,
    )

    numeric_features = {
        "GPA": [float(row["GPA"]) for row in students],
        "starting_year": [float(row["starting_year"]) for row in students],
        "study_year": [float(row["study_year"]) for row in students],
    }
    for name in course_names:
        numeric_features[f"grade__{name}"] = [
            GRADE_CODES.get(row[f"grade__{name}"]) for row in students
        ]
        numeric_features[f"exam_attempts__{name}"] = [
            int(row[f"exam_attempts__{name}"]) if row[f"exam_attempts__{name}"] else None
            for row in students
        ]
    features = list(numeric_features)
    matrix = []
    for feature in features:
        matrix.append({
            "feature": feature,
            **{
                other: pearson(numeric_features[feature], numeric_features[other])
                for other in features
            },
        })
    write_csv(DATA_DIR / "synthetic_correlation_matrix.csv", ["feature", *features], matrix)
    print(f"Wrote {len(students)} students, {len(COURSES)} courses, and {len(features)} correlation features to {DATA_DIR}")


if __name__ == "__main__":
    main()
