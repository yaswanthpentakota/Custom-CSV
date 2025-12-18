from io import StringIO
from custom_csv import CustomCsvWriter, CustomCsvReader

rows = [
    ["plain", "with,comma", 'contains "quote"', "multi\nline", ""]
]

# Write to memory
buf = StringIO(newline="")
writer = CustomCsvWriter(buf)
writer.write_rows(rows)

# Reset buffer and read back
buf.seek(0)
reader = CustomCsvReader(buf)
for row in reader:
    print(row)
