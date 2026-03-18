import os
import pickle
from music21 import converter, note, chord

DATA_PATH = "data/midi"

notes = []

def get_notes():
    for root, dirs, files in os.walk(DATA_PATH):
        for file in files:
            if file.endswith(".mid") or file.endswith(".midi"):
                file_path = os.path.join(root, file)
                print("Processing:", file_path)

                try:
                    midi = converter.parse(file_path)

                    # ✅ Use ALL notes directly (no instrument issues)
                    notes_to_parse = midi.flat.notes

                    for element in notes_to_parse:
                        if isinstance(element, note.Note):
                            notes.append(str(element.pitch))
                        elif isinstance(element, chord.Chord):
                            notes.append('.'.join(str(n) for n in element.normalOrder))

                except Exception as e:
                    print("❌ Skipping file:", file_path)

    return notes

if __name__ == "__main__":
    notes = get_notes()

    with open("notes.pkl", "wb") as f:
        pickle.dump(notes, f)

    print("✅ Notes extracted:", len(notes))