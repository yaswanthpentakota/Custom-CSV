class CustomCsvReader:
    def __init__(self, file, delimiter=",", quotechar='"'):
        self._file = file
        self._delimiter = delimiter
        self._quotechar = quotechar

    def __iter__(self):
        return self

    def __next__(self):
        self._buffer = []
        self._row = []
        self._in_quote = False

        while True:
            ch = self._file.read(1)

            # End of file
            if ch == "":
                if self._buffer or self._row:
                    self._commit_field()
                    return self._row
                raise StopIteration

            if self._in_quote:
                if ch == self._quotechar:
                    lookahead = self._file.read(1)
                    if lookahead == self._quotechar:
                        # Escaped quote
                        self._buffer.append(self._quotechar)
                    else:
                        # End of quoted field
                        self._in_quote = False
                        if lookahead:
                            self._pushback_char(lookahead)
                else:
                    self._buffer.append(ch)
            else:
                if ch == self._delimiter:
                    self._commit_field()
                elif ch == self._quotechar:
                    self._in_quote = True
                elif ch == "\n":
                    self._commit_field()
                    return self._row
                else:
                    self._buffer.append(ch)
    def _commit_field(self):
        self._row.append("".join(self._buffer))
        self._buffer.clear()

    def _pushback_char(self, ch):
        from io import StringIO
        remainder = self._file.read()
        self._file = StringIO(ch + remainder)
