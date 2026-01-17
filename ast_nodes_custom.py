# ast_nodes.py

from typing import List, Optional


# Base Node
class Node:
    pass


# Top-level program
class Program(Node):
    def __init__(self, statements: List[Node]):
        self.statements = statements

    def __repr__(self):
        return f"Program(statements={self.statements})"


# Tempo statement
class Tempo(Node):
    def __init__(self, bpm: float):
        self.bpm = bpm

    def __repr__(self):
        return f"Tempo(bpm={self.bpm})"


# Instrument statement
class Instrument(Node):
    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return f"Instrument(name='{self.name}')"


# Play note statement
class Play(Node):
    def __init__(
        self, note: str, duration: Optional[float] = 1.0, volume: Optional[int] = 100
    ):
        self.note = note
        self.duration = duration
        self.volume = volume

    def __repr__(self):
        return (
            f"Play(note='{self.note}', duration={self.duration}, volume={self.volume})"
        )


# Play chord statement
class Chord(Node):
    def __init__(
        self,
        notes: List[str],
        duration: Optional[float] = 1.0,
        volume: Optional[int] = 100,
    ):
        self.notes = notes
        self.duration = duration
        self.volume = volume

    def __repr__(self):
        return (
            f"Chord(notes={self.notes}, duration={self.duration}, volume={self.volume})"
        )


# Rest statement
class Rest(Node):
    def __init__(self, duration: float):
        self.duration = duration

    def __repr__(self):
        return f"Rest(duration={self.duration})"


# Repeat loop
class Repeat(Node):
    def __init__(self, times: int, body: List[Node]):
        self.times = times
        self.body = body

    def __repr__(self):
        return f"Repeat(times={self.times}, body={self.body})"


output = Program(
    [
        Tempo(120),
        Instrument("piano"),
        Play("C4", duration=1, volume=100),
        Repeat(2, [Rest(0.5)]),
    ]
)
