# Synthetic student data

These files are generated examples, not real student records or observed AUEB outcomes.
They must not be presented as evidence of actual student performance or used to make
real student decisions without validation on appropriately obtained real data.

Run `python3 scripts/generate_synthetic_data.py` from the repository root to regenerate:

- `synthetic_students.csv`: 500 synthetic students, their department, starting year
  (2016–2026), simulated study year (1–4), GPA (0–10), a specialization when
  applicable, one categorical outcome column per course, and one exam-attempt count
  column per course.
- `course_catalog.csv`: distinct courses transcribed from the supplied 2026–27 PDF,
  with semester, category, specialization, and availability metadata. Repeated course
  titles are represented once, with additional semesters recorded separately.
- `synthetic_correlation_matrix.csv`: pairwise Pearson correlations for GPA, starting
  year, study year, course grade codes, and exam-attempt counts. The department is
  constant across the dataset, so it is not included in the numeric matrix.

Grades use `Failed`, `Medium`, `Good`, `Excellent`, and `Not-tested`. For correlations,
the first four are encoded as 1–4 in that order. `Not-tested` is treated as missing,
not as a low grade; unattempted courses have a blank attempt count. Correlations use
pairwise complete observations, so the number of students contributing can differ by
cell. Blank matrix cells mean there were too few observations or no variation.

The simulation uses a shared latent ability to give grades and GPA plausible
relationships. Students progress through semesters based on their starting year,
choose one specialization, and take a small sample of available electives. These are
transparent modeling assumptions, not facts about actual student behavior. The fixed
default random seed makes generated files reproducible; use `--seed` to change it.
