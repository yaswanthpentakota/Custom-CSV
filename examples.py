from io import StringIO
from custom_csv import CustomCsvReader

data = 'a,"b,c","d""e"\n'
buf = StringIO(data)
reader = CustomCsvReader(buf)

for row in reader:
    print(row)
