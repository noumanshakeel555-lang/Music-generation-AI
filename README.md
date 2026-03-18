🎼 AI Music Generator (CPU-Based) using LSTM

A deep learning project that generates original music compositions using Long Short-Term Memory (LSTM) neural networks — designed to run entirely on CPU without requiring GPU acceleration.

🚀 Overview

This project demonstrates how Artificial Intelligence can be used in creative domains like music. The model is trained on MIDI datasets to learn musical patterns, sequences, and structures, and then generates entirely new compositions.

Unlike many deep learning projects that rely on GPUs, this system is optimized to run on standard CPU environments, making it more accessible and portable.

✨ Features

🎵 Generates original music in MIDI format

🧠 LSTM-based sequence modeling

💻 Fully CPU-compatible (no GPU required)

📊 Trained on large-scale MIDI datasets (~480k+ notes)

🎹 Supports notes and chord generation

📁 Handles nested dataset structures (artist folders)

🛠 Robust preprocessing with error handling

🧠 Tech Stack

Python

TensorFlow / Keras

Music21

NumPy

📂 Project Structure
music-ai/
│── data/
│    └── midi/
│
│── output/
│    └── generated.mid
│
│── preprocess.py
│── train.py
│── generate.py
│── notes.pkl
│── model.h5
⚙️ How It Works
1️⃣ Data Preprocessing

Extracts notes and chords from MIDI files

Converts musical data into sequences for training

2️⃣ Model Training

Uses LSTM layers to learn temporal patterns in music

Trained entirely on CPU without hardware acceleration

3️⃣ Music Generation

Predicts the next note in a sequence

Produces a new MIDI file with generated melodies

▶️ Usage
Step 1: Preprocess Data
python preprocess.py
Step 2: Train Model
python train.py
Step 3: Generate Music
python generate.py
🎧 Output

The model generates a MIDI file:

output/generated.mid

Playable in:

VLC Media Player

FL Studio

Ableton Live

Any DAW

⚡ Performance Notes

Trained on ~480,000+ notes

Runs entirely on CPU

Training may take several hours depending on dataset size

Optimized for functionality over hardware dependency

💡 Future Improvements

🎼 Transformer-based music generation

🎧 MIDI to audio conversion

🌐 Web interface for live generation

🎹 Multi-instrument support

⚡ Optional GPU acceleration version

🤝 Contributing

Contributions are welcome! Feel free to fork and improve the project.

📜 License

MIT License

⭐ Final Note

This project highlights that powerful AI models can still be built and executed without high-end hardware, making deep learning more accessible to everyone.