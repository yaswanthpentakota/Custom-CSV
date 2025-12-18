import random
import string
import timeit
from io import StringIO
import csv
from custom_csv import CustomCsvReader, CustomCsvWriter

# Generate synthetic dataset
def random_field(hard=True):
    base = "".join(random.choices(string.ascii_letters + string.digits, k=random.randint(3, 15)))
    if hard:
        if random.random() < 0.3:
            base += ","
        if random.random() < 0.3:
            base += '"'
        if random.random() < 0.2:
            base += "\n"
    return base

def generate_rows(n_rows=10000, n_cols=5):
    return [[random_field(True) for _ in range(n_cols)] for _ in range(n_rows)]

# Benchmark functions
def time_custom_write(rows):
    buf = StringIO(newline="")
    writer = CustomCsvWriter(buf)
    writer.write_rows(rows)
    return buf

def time_std_write(rows):
    buf = StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerows(rows)
    return buf

def time_custom_read(buf):
    buf.seek(0)
    reader = CustomCsvReader(buf)
    return list(reader)

def time_std_read(buf):
    buf.seek(0)
    r = csv.reader(buf)
    return list(r)

def main():
    random.seed(42)
    rows = generate_rows()

    # Verify correctness
    buf_custom = time_custom_write(rows)
    assert time_custom_read(buf_custom) == rows

    buf_std = time_std_write(rows)
    assert time_std_read(buf_std) == rows

    # Benchmark
    repeats = 3
    custom_write_time = timeit.timeit(lambda: time_custom_write(rows), number=repeats)
    std_write_time = timeit.timeit(lambda: time_std_write(rows), number=repeats)

    buf_for_custom = time_custom_write(rows)
    buf_for_std = time_std_write(rows)

    custom_read_time = timeit.timeit(lambda: time_custom_read(buf_for_custom), number=repeats)
    std_read_time = timeit.timeit(lambda: time_std_read(buf_for_std), number=repeats)

    print("Benchmark results (seconds, averaged over", repeats, "runs):")
    print(f"  Custom write: {custom_write_time / repeats:.6f}")
    print(f"  Std    write: {std_write_time / repeats:.6f}")
    print(f"  Custom read : {custom_read_time / repeats:.6f}")
    print(f"  Std    read : {std_read_time / repeats:.6f}")

if __name__ == "__main__":
    main()