from pydub import AudioSegment

audio = AudioSegment.from_wav("audio.wav")
audio = audio.set_frame_rate(22050)
audio = audio.normalize()
audio.export("cleaned_audio.wav", format="wav")