import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES
from PIL import Image, ImageTk
import speech_recognition as sr
import pyttsx3
import pyperclip

# Initialize Translator and Speech Engine
translator = Translator()
engine = pyttsx3.init()
recognizer = sr.Recognizer()

# Function to resize background image when window size changes
def resize_bg(event=None):
    global bg_photo  # Prevent garbage collection
    new_width = root.winfo_width()
    new_height = root.winfo_height()

    # Resize the image
    resized_image = original_bg.resize((new_width, new_height), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(resized_image)
    bg_label.config(image=bg_photo)

# Function to translate text
def update_translation():
    selected_language = language_combobox.get()
    input_text = text_field.get()
    
    if input_text.strip():
        detected_lang = translator.detect(input_text).lang  # Auto-detect input language
        translated_text = translator.translate(input_text, src=detected_lang, dest=languages[selected_language]).text
        translated_label.config(text=f"Translation: {translated_text}")
        history.append((input_text, translated_text))  # Save history
    else:
        translated_label.config(text="")

# Function to copy translation to clipboard
def copy_to_clipboard():
    pyperclip.copy(translated_label.cget("text").replace("Translation: ", ""))
    messagebox.showinfo("Copied", "Translation copied to clipboard!")

# Function to speak the translated text
def speak_translation():
    text = translated_label.cget("text").replace("Translation: ", "")
    if text:
        engine.say(text)
        engine.runAndWait()

# Function to listen and convert speech to text
def speech_to_text():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        messagebox.showinfo("Listening", "Speak Now...")
        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio)
            text_field.delete(0, tk.END)
            text_field.insert(0, text)
        except sr.UnknownValueError:
            messagebox.showerror("Error", "Could not understand the audio")
        except sr.RequestError:
            messagebox.showerror("Error", "Speech Recognition Service Unavailable")

# Function to view translation history
def view_history():
    history_window = tk.Toplevel(root)
    history_window.title("Translation History")
    history_window.geometry("400x400")
    
    history_text = tk.Text(history_window, wrap=tk.WORD, font=("Arial", 12))
    history_text.pack(expand=True, fill=tk.BOTH)
    
    for entry in history:
        history_text.insert(tk.END, f"Original: {entry[0]}\nTranslated: {entry[1]}\n---\n")

# Initialize main application window
root = tk.Tk()
root.title("Enhanced Multilingual Translator App")
root.geometry("800x600")
root.state('zoomed')
root.resizable(True, True)

# Load Background Image
image_path = r"E:\PYTHON_FILES\Multilingual\img\download.jpeg" # Use raw string to prevent escape errors
original_bg = Image.open(image_path)

# Create Background Label
bg_photo = ImageTk.PhotoImage(original_bg)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(relwidth=1, relheight=1)

# Bind the window resize event to adjust the background
root.bind("<Configure>", resize_bg)

# UI Elements
title_label = tk.Label(root, text="Enhanced Multilingual Translator", font=("Arial", 20, "bold"), bg="white")
title_label.pack(pady=20)

language_label = tk.Label(root, text="Select a Language:", font=("Arial", 14), bg="white")
language_label.pack(pady=10)

languages = {
    "Afrikaans": "af",
    "Albanian": "sq",
    "Amharic": "am",
    "Arabic": "ar",
    "Armenian": "hy",
    "Azerbaijani": "az",
    "Basque": "eu",
    "Belarusian": "be",
    "Bengali": "bn",
    "Bosnian": "bs",
    "Bulgarian": "bg",
    "Burmese": "my",
    "Catalan": "ca",
    "Chinese (Simplified)": "zh-cn",
    "Chinese (Traditional)": "zh-tw",
    "Corsican": "co",
    "Croatian": "hr",
    "Czech": "cs",
    "Danish": "da",
    "Dutch": "nl",
    "English": "en",
    "Esperanto": "eo",
    "Estonian": "et",
    "Filipino": "tl",
    "Finnish": "fi",
    "French": "fr",
    "Galician": "gl",
    "Georgian": "ka",
    "German": "de",
    "Greek": "el",
    "Gujarati": "gu",
    "Haitian Creole": "ht",
    "Hausa": "ha",
    "Hawaiian": "haw",
    "Hebrew": "iw",
    "Hindi": "hi",
    "Hmong": "hmn",
    "Hungarian": "hu",
    "Icelandic": "is",
    "Igbo": "ig",
    "Indonesian": "id",
    "Irish": "ga",
    "Italian": "it",
    "Japanese": "ja",
    "Javanese": "jv",
    "Kannada": "kn",
    "Kazakh": "kk",
    "Khmer": "km",
    "Kinyarwanda": "rw",
    "Korean": "ko",
    "Kurdish": "ku",
    "Kyrgyz": "ky",
    "Lao": "lo",
    "Latin": "la",
    "Latvian": "lv",
    "Lithuanian": "lt",
    "Luxembourgish": "lb",
    "Macedonian": "mk",
    "Malagasy": "mg",
    "Malay": "ms",
    "Malayalam": "ml",
    "Maltese": "mt",
    "Maori": "mi",
    "Marathi": "mr",
    "Mongolian": "mn",
    "Nepali": "ne",
    "Norwegian": "no",
    "Odia": "or",
    "Pashto": "ps",
    "Persian": "fa",
    "Polish": "pl",
    "Portuguese": "pt",
    "Punjabi": "pa",
    "Romanian": "ro",
    "Russian": "ru",
    "Samoan": "sm",
    "Scots Gaelic": "gd",
    "Serbian": "sr",
    "Shona": "sn",
    "Sindhi": "sd",
    "Sinhala": "si",
    "Slovak": "sk",
    "Slovenian": "sl",
    "Somali": "so",
    "Spanish": "es",
    "Sundanese": "su",
    "Swahili": "sw",
    "Swedish": "sv",
    "Tamil": "ta",
    "Tatar": "tt",
    "Telugu": "te",
    "Thai": "th",
    "Turkish": "tr",
    "Ukrainian": "uk",
    "Urdu": "ur",
    "Uzbek": "uz",
    "Vietnamese": "vi",
    "Welsh": "cy",
    "Xhosa": "xh",
    "Yiddish": "yi",
    "Yoruba": "yo",
    "Zulu": "zu"
}
language_combobox = ttk.Combobox(root, font=("Arial", 14), values=list(languages.keys()))
language_combobox.set('English')
language_combobox.pack(pady=10)

input_label = tk.Label(root, text="Enter Text or Speak:", font=("Arial", 14), bg="white")
input_label.pack(pady=10)

text_field = tk.Entry(root, font=("Arial", 18), bd=1, relief="solid", width=40)
text_field.pack(pady=10, ipadx=10, ipady=5)

translate_button = tk.Button(root, text="Translate", font=("Arial", 14, "bold"), command=update_translation, bg="grey", fg="white")
translate_button.pack(pady=10)

# Button Frame
button_frame = tk.Frame(root, bg="white")
button_frame.pack(pady=5)

speech_button = tk.Button(button_frame, text="🎤 Speak", font=("Arial", 12), command=speech_to_text)
speech_button.pack(side=tk.LEFT, padx=5)

copy_button = tk.Button(button_frame, text="📋 Copy", font=("Arial", 12), command=copy_to_clipboard)
copy_button.pack(side=tk.LEFT, padx=5)

speak_button = tk.Button(button_frame, text="🔊 Listen", font=("Arial", 12), command=speak_translation)
speak_button.pack(side=tk.LEFT, padx=5)

history_button = tk.Button(button_frame, text="🕒 History", font=("Arial", 12), command=view_history)
history_button.pack(side=tk.LEFT, padx=5)

translated_label = tk.Label(root, text="", font=("Arial", 20, "bold"), fg="blue", bg="white")
translated_label.pack(pady=30)

footer_label = tk.Label(root, text="Created by @SAP Zombies", font=("Arial", 12, "italic"), bg="white")
footer_label.pack(side=tk.BOTTOM, pady=20)

# Translation History
history = []

# Start the Application
root.mainloop()
