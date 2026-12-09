import csv, glob, sys

folder = sys.argv[1]

def rows(pattern):
    n = 0
    for f in sorted(glob.glob(f"{folder}/{pattern}")):
        with open(f, newline="") as fh:
            n += sum(1 for _ in csv.DictReader(fh))
    return n

expected = {"loans.csv": 2000, "customers.csv": 1800, "repayments.csv": 11091}
for name, want in expected.items():
    got = rows(name)
    assert got == want, f"{name}: expected {want} rows, got {got}"

files = sorted(glob.glob(f"{folder}/loan_changes_*.csv"))
assert len(files) == 7, f"expected 7 change files, got {len(files)}"
assert rows("loan_changes_*.csv") == 14330, "unexpected total change rows"
print("data checks passed")
