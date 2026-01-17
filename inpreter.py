# music_interpreter.py

import pygame.midi
import time
from ast_nodes_custom import *
from parser import *
from lexer import *

# Map instrument names to MIDI program numbers
INSTRUMENTS = {
    "piano": 0,
    "violin": 40,
    "flute": 73,
    "drum": 118,  # Standard GM drum kit may vary
    # add more as needed
}

class Interpreter:
    def __init__(self, ast: Program):
        self.ast = ast
        self.tempo = 120  # default BPM
        self.current_instrument = "piano"
        pygame.midi.init()
        self.midi_out = pygame.midi.Output(0)
        self.set_instrument(self.current_instrument)

    def set_instrument(self, name: str):
        self.current_instrument = name
        program = INSTRUMENTS.get(name, 0)
        self.midi_out.set_instrument(program)

    def note_to_midi(self, note: str) -> int:
        """Convert note string like C4, F#5 to MIDI number"""
        note_map = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3,
                    "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8,
                    "A": 9, "A#": 10, "Bb": 10, "B": 11}
        if len(note) == 2:  # e.g., C4
            key = note[0]
            octave = int(note[1])
        else:  # e.g., F#4
            key = note[:2]
            octave = int(note[2])
        return 12 * (octave + 1) + note_map[key]

    def wait(self, duration: float):
        # Convert duration in beats to seconds
        seconds = duration * 60 / self.tempo
        time.sleep(seconds)

    def play_note(self, note: str, duration=1.0, volume=100):
        midi_note = self.note_to_midi(note)
        self.midi_out.note_on(midi_note, volume)
        self.wait(duration)
        self.midi_out.note_off(midi_note, volume)

    def play_chord(self, notes, duration=1.0, volume=100):
        midi_notes = [self.note_to_midi(n) for n in notes]
        for n in midi_notes:
            self.midi_out.note_on(n, volume)
        self.wait(duration)
        for n in midi_notes:
            self.midi_out.note_off(n, volume)

    def execute_node(self, node):
        if isinstance(node, Tempo):
            self.tempo = node.bpm
        elif isinstance(node, Instrument):
            self.set_instrument(node.name)
        elif isinstance(node, Play):
            self.play_note(node.note, node.duration, node.volume)
        elif isinstance(node, Chord):
            self.play_chord(node.notes, node.duration, node.volume)
        elif isinstance(node, Rest):
            self.wait(node.duration)
        elif isinstance(node, Repeat):
            for _ in range(node.times):
                for stmt in node.body:
                    self.execute_node(stmt)
        else:
            raise RuntimeError(f"Unknown node type: {type(node)}")

    def run(self):
        for stmt in self.ast.statements:
            self.execute_node(stmt)
        self.midi_out.close()
        pygame.midi.quit()



code = """

tempo 1000
instrument piano
play E4 duration 1
play E4 duration 1
play F4 duration 1
play G4 duration 1
play G4 duration 1
play F4 duration 1
play E4 duration 1
play D4 duration 1

play C4 duration 1
play C4 duration 1
play D4 duration 1
play E4 duration 1
play E4 duration 1.5
rest 0.5

play D4 duration 1
play D4 duration 2

"""

tokens = lex(code)
parser = Parser(tokens)
ast = parser.parse()

interpreter = Interpreter(ast)
interpreter.run()
