from typing import List, Optional, TextIO

class CustomCsvReader:
    def __init__(self, file: TextIO, delimiter: str = ",", quotechar: str = '"'):
        self._file = file
        self._delimiter = delimiter
        self._quotechar = quotechar
        # one-character pushback buffer
        self._pushback: Optional[str] = None

    def __iter__(self):
        return self

    def __next__(self) -> List[str]:
        self._buffer: List[str] = []
        self._row: List[str] = []
        self._in_quote: bool = False

        while True:
            # read from pushback buffer if available
            if self._pushback is not None:
                ch = self._pushback
                self._pushback = None
            else:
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
        """Commit current buffer as a field into the row."""
        self._row.append("".join(self._buffer))
        self._buffer.clear()

    def _pushback_char(self, ch: str):
        """Store one character to be returned on the next read."""
        self._pushback = ch


class CustomCsvWriter:
    def __init__(self, file: TextIO, delimiter: str = ",", quotechar: str = '"', lineterminator: str = "\n"):
        self._file = file
        self._delimiter = delimiter
        self._quotechar = quotechar
        self._lineterminator = lineterminator

    def write_row(self, row: List[str]):
        fields = [self._format_field(value) for value in row]
        line = self._delimiter.join(fields) + self._lineterminator
        self._file.write(line)

    def write_rows(self, rows: List[List[str]]):
        for row in rows:
            self.write_row(row)

    def _format_field(self, value) -> str:
        s = str(value)
        needs_quote = (
            self._delimiter in s or
            self._quotechar in s or
            "\n" in s or "\r" in s
        )
        if needs_quote:
            escaped = s.replace(self._quotechar, self._quotechar * 2)
            return f'{self._quotechar}{escaped}{self._quotechar}'
        return s