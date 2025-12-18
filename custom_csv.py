class CustomCsvReader:
    def __init__(self, file, delimiter=",", quotechar='"'):
        self._file = file
        self._delimiter = delimiter
        self._quotechar = quotechar

    def __iter__(self):
        return self

    def __next__(self):
        # TODO: implement parsing logic
        raise StopIteration
