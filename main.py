import cv2
import pyttsx3
import time
import os
import speech_recognition as sr
import threading

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen_or_type():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("🎤 Listening... (or press Enter to type)")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            print(f"🗣️ You said: {text}")
            return text
    except (sr.UnknownValueError, sr.WaitTimeoutError, OSError):
        print("🔇 Couldn't understand or no mic input. Please type your message.")
        return input("⌨️ Type your message: ")

def animate_face():
    # Image path with possible name variations (lowercase and uppercase)
    image_path = "assets/face.jpg"
    image_path_alt = "assets/fACE.JPG"  # Case-sensitive alternative

    # Check if the image exists
    if os.path.exists(image_path):
        face = cv2.imread(image_path)
    elif os.path.exists(image_path_alt):
        face = cv2.imread(image_path_alt)
    else:
        print("❌ Image file not found!")
        return

    if face is None:
        print("❌ Failed to load the image.")
        return

    start_time = time.time()
    while time.time() - start_time < 5:  # Animate for 5 seconds
        cv2.imshow("Talking Face", face)
        cv2.waitKey(300)
        cv2.imshow("Talking Face", face * 0)  # blink
        cv2.waitKey(200)

    cv2.imshow("Talking Face", face)
    cv2.waitKey(1000)
    cv2.destroyAllWindows()

# MAIN FLOW
def main():
    # First, attempt to get voice input
    text = listen_or_type()

    if text:  # If voice input is detected, animate face and speak
        # Use threading to animate while speaking
        speak_thread = threading.Thread(target=speak, args=(f"You said: {text}",))
        animate_thread = threading.Thread(target=animate_face)

        speak_thread.start()
        animate_thread.start()

        speak_thread.join()
        animate_thread.join()
    else:  # If no voice input, proceed with typing input and no animation
        print("No voice input detected. You may now type your message.")
        typed_message = input("⌨️ Type your message: ")
        print(f"You typed: {typed_message}")
        # Optionally add face animation or other logic here if needed

if __name__ == "__main__":
    main()
