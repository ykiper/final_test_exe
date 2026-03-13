import speech_recognition as sr

r = sr.Recognizer()

file_path = r"C:\podcasts\download (8).wav"

# Use AudioFile instead of the older WavFile
with sr.AudioFile(file_path) as source:
    audio = r.record(source)

try:
    # Use recognize_google() instead of recognize()
    print("Transcription: " + r.recognize_google(audio))

# Use modern exception handling for the SpeechRecognition library
except sr.UnknownValueError:
    print("Google Speech Recognition could not understand the audio.")
except sr.RequestError as e:
    print(f"Could not request results from Google")