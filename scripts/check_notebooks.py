import glob, json, sys

folder = sys.argv[1]
paths = sorted(glob.glob(f"{folder}/*.ipynb"))
if not paths:
    print("no notebooks found, nothing to check")
    sys.exit(0)

for path in paths:
    with open(path, encoding="utf-8") as fh:
        nb = json.load(fh)
    for i, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        if src.lstrip().startswith("%"):
            continue
        compile(src, f"{path} cell {i}", "exec")
    print(f"{path}: ok")
