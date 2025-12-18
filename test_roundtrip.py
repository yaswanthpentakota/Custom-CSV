from io import StringIO
import csv
from custom_csv import CustomCsvReader, CustomCsvWriter

# Test rows with tricky cases
rows = [
    ["plain", "with,comma", 'contains "quote"', "multi\nline", ""],
    ["a", "b,c", "d\"e", "end"],
    ["", "empty field", "trailing,"],
    ["multi\rline", "CRLF\r\ninside", "quote \"\" escaped"],
]

# --- Write using your CustomCsvWriter ---
buf = StringIO(newline="")
writer = CustomCsvWriter(buf)
writer.write_rows(rows)

# --- Read back using your CustomCsvReader ---
buf.seek(0)
reader = CustomCsvReader(buf)
custom_output = list(reader)

# --- Read back using Python's built-in csv.reader ---
buf.seek(0)
std_output = list(csv.reader(buf))

# --- Compare results ---
print("Original rows:")
print(rows)
print("\nCustom reader output:")
print(custom_output)
print("\nStdlib reader output:")
print(std_output)

# --- Assertions ---
assert custom_output == rows, "Custom reader failed round-trip"
assert std_output == rows, "Stdlib reader failed round-trip"
print("\n✅ Round-trip verified: both readers match the original rows")