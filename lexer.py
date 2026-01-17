# music_lexer.py

import re

# Token types
TOKEN_SPEC = [
    ("NUMBER", r"\d+(\.\d+)?"),  # integer or float
    ("NOTE", r"[A-G](#|b)?\d"),  # e.g., C4, F#5
    ("INSTRUMENT", r"instrument\b"),
    ("PLAY", r"play\b"),
    ("CHORD", r"chord\b"),
    ("REST", r"rest\b"),
    ("TEMPO", r"tempo\b"),
    ("REPEAT", r"repeat\b"),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("COMMA", r","),
    ("DURATION", r"duration\b"),
    ("VOLUME", r"volume\b"),
    ("IDENTIFIER", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("SKIP", r"[ \t\n]+"),  # spaces and newlines
    ("MISMATCH", r"."),  # any other character
]

TOKEN_REGEX = "|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPEC)
TOKEN_PATTERN = re.compile(TOKEN_REGEX)


class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}({self.value})"


def lex(code):
    tokens = []
    for match in TOKEN_PATTERN.finditer(code):
        type_ = match.lastgroup
        value = match.group()
        if type_ == "SKIP":
            continue
        elif type_ == "MISMATCH":
            raise SyntaxError(f"Unexpected character: {value}")
        tokens.append(Token(type_, value))
    return tokens


if __name__ == "__main__":
    code = """
    tempo 120
    instrument piano
    play C4 duration 1 volume 100
    repeat 2 {
        rest 0.5
    }
    """
    for token in lex(code):
        print(token)
