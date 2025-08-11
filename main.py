import wikipedia
import os
import sounddevice as sd
import scipy.io.wavfile as wavfile
import uuid
from TTS.api import TTS
import torch
import gc
import warnings



def split_text(text, max_length=250):
    """Split text into chunks under max_length characters, preserving sentence structure."""
    words = text.split()
    chunks = []
    current_chunk = ""
    for word in words:
        if len(current_chunk) + len(word) + 1 <= max_length:
            current_chunk += (word + " ")
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = word + " "
    if current_chunk:
        chunks.append(current_chunk.strip())
    return chunks

gc.collect()
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cpu")
print("Model loaded successfully!")

reference_wav = "D:/PycharmProjects/voice 6/output.wav"

print("🔍 Welcome to the Wikipedia Voice Assistant!")
print("Type your question or topic below. Type 'exit' to quit.\n")

while True:
    query = input("search here: ")
    if query.lower() == 'exit':
        break

    try:
        result = wikipedia.summary(query, sentences=2)
        print("\n🧠 Wikipedia says:", result)

        sentences = result.split('. ')
        for i, sent in enumerate(sentences):
            if sent.strip():
                # Split long sentences into chunks
                chunks = split_text(sent)
                for chunk in chunks:
                    if chunk.strip():
                        filename = f"voice_{uuid.uuid4()}.wav"
                        tts.tts_to_file(text=chunk,
                                        speaker_wav=reference_wav,
                                        language="en",
                                        file_path=filename)
                        # Play audio using sounddevice
                        sample_rate, data = wavfile.read(filename)
                        sd.play(data, sample_rate)
                        sd.wait()  # Wait for playback to finish
                        os.remove(filename)

    except wikipedia.exceptions.DisambiguationError as e:
        print(f"⚠️ Your search term is ambiguous. Try a more specific term.\nSuggestions: {e.options[:5]}")
    except wikipedia.exceptions.PageError:
        print("❌ No page found for that topic.")
    except Exception as e:
        print("❗ An error occurred:", str(e))

warnings.filterwarnings("ignore", category=UserWarning)