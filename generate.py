import numpy as np
import pickle
from music21 import instrument, note, stream, chord
from tensorflow.keras.models import load_model
import random

# Load notes and model
with open("notes.pkl", "rb") as f:
    notes = pickle.load(f)

model = load_model("model.h5")

pitchnames = sorted(set(notes))
n_vocab = len(pitchnames)

note_to_int = dict((note, number) for number, note in enumerate(pitchnames))
int_to_note = dict((number, note) for number, note in enumerate(pitchnames))

sequence_length = 100

# Prepare input
start = random.randint(0, len(notes) - sequence_length - 1)
pattern = [note_to_int[n] for n in notes[start:start + sequence_length]]

prediction_output = []

# Generate 200 notes
for note_index in range(200):
    prediction_input = np.reshape(pattern, (1, len(pattern), 1))
    prediction_input = prediction_input / float(n_vocab)

    prediction = model.predict(prediction_input, verbose=0)

    index = np.argmax(prediction)
    result = int_to_note[index]

    prediction_output.append(result)
    pattern.append(index)
    pattern = pattern[1:]

# Convert to MIDI
offset = 0
output_notes = []

for pattern in prediction_output:
    if '.' in pattern:
        notes_in_chord = pattern.split('.')
        notes = []
        for n in notes_in_chord:
            new_note = note.Note(int(n))
            new_note.storedInstrument = instrument.Piano()
            notes.append(new_note)
        new_chord = chord.Chord(notes)
        new_chord.offset = offset
        output_notes.append(new_chord)
    else:
        new_note = note.Note(pattern)
        new_note.offset = offset
        new_note.storedInstrument = instrument.Piano()
        output_notes.append(new_note)

    offset += 0.5

midi_stream = stream.Stream(output_notes)
midi_stream.write('midi', fp='output/generated.mid')

print("🎵 Music generated!")