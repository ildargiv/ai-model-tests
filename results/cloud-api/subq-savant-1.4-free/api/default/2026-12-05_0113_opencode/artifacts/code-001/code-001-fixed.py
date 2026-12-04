import csv
import sys


def main():
    if len(sys.argv) < 3:
        print("ERROR: missing arguments", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    try:
        n = int(sys.argv[2])
    except ValueError:
        print("ERROR: missing arguments", file=sys.stderr)
        sys.exit(1)

    try:
        f = open(path, newline="")
    except FileNotFoundError:
        print("ERROR: file not found", file=sys.stderr)
        sys.exit(1)

    with f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)

    rows.sort(key=lambda r: float(r["sales"]), reverse=True)
    top = rows[:n]

    writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
    writer.writeheader()
    for row in top:
        writer.writerow(row)


if __name__ == "__main__":
    main()
