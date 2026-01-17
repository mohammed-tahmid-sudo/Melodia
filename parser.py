
from lexer import *
from ast_nodes_custom import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, type_):
        token = self.current()
        if token and token.type == type_:
            self.pos += 1
            return token
        raise SyntaxError(f"Expected {type_}, got {token}")

    def parse(self) -> Program:
        statements = []
        while self.current():
            statements.append(self.statement())
        return Program(statements)

    def statement(self) -> Node:
        token = self.current()
        if token.type == "TEMPO":
            return self.tempo_stmt()
        elif token.type == "INSTRUMENT":
            return self.instrument_stmt()
        elif token.type == "PLAY":
            return self.play_stmt()
        elif token.type == "CHORD":
            return self.chord_stmt()
        elif token.type == "REST":
            return self.rest_stmt()
        elif token.type == "REPEAT":
            return self.repeat_stmt()
        else:
            raise SyntaxError(f"Unexpected token {token}")

    def tempo_stmt(self) -> Tempo:
        self.eat("TEMPO")
        bpm = float(self.eat("NUMBER").value)
        return Tempo(bpm)

    def instrument_stmt(self) -> Instrument:
        self.eat("INSTRUMENT")
        name = self.eat("IDENTIFIER").value
        return Instrument(name)

    def play_stmt(self) -> Play:
        self.eat("PLAY")
        note = self.eat("NOTE").value
        duration = 1.0
        volume = 100

        while self.current() and self.current().type in ("DURATION", "VOLUME"):
            if self.current().type == "DURATION":
                self.eat("DURATION")
                duration = float(self.eat("NUMBER").value)
            elif self.current().type == "VOLUME":
                self.eat("VOLUME")
                volume = int(self.eat("NUMBER").value)

        return Play(note, duration, volume)

    def chord_stmt(self) -> Chord:
        self.eat("CHORD")
        notes = [self.eat("NOTE").value]

        while self.current() and self.current().type == "COMMA":
            self.eat("COMMA")
            notes.append(self.eat("NOTE").value)

        duration = 1.0
        volume = 100
        while self.current() and self.current().type in ("DURATION", "VOLUME"):
            if self.current().type == "DURATION":
                self.eat("DURATION")
                duration = float(self.eat("NUMBER").value)
            elif self.current().type == "VOLUME":
                self.eat("VOLUME")
                volume = int(self.eat("NUMBER").value)

        return Chord(notes, duration, volume)

    def rest_stmt(self) -> Rest:
        self.eat("REST")
        duration = float(self.eat("NUMBER").value)
        return Rest(duration)

    def repeat_stmt(self) -> Repeat:
        self.eat("REPEAT")
        times = int(self.eat("NUMBER").value)
        self.eat("LBRACE")
        body = []
        while self.current() and self.current().type != "RBRACE":
            body.append(self.statement())
        self.eat("RBRACE")
        return Repeat(times, body)




code = """
tempo 120
instrument piano
play C4 duration 1 volume 100
chord C4,E4,G4 duration 2 volume 90
repeat 2 {
    rest 0.5
    play D4
}
"""

tokens = lex(code)
parser = Parser(tokens)
ast = parser.parse()
print(ast)
