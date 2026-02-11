#!/usr/bin/env python
# coding: utf-8


import tkinter as tk
import os
import pyttsx3
from gtts import gTTS
from tkinter import messagebox
from tkinter import filedialog

engine = pyttsx3.init()

root = tk.Tk()
root.geometry("500x300")
root.title("Text-to-Speech Converter")


label1 = tk.Label(root, text="Enter Text to Convert to Speech")
label1.pack()


text_input = tk.Entry(root, width=50)
text_input.pack()


label2 = tk.Label(root, text="Select Voice")
label2.pack()


voice_selection = tk.StringVar()
voice_selection.set("male")

male_radio = tk.Radiobutton(root, text="Male", variable=voice_selection, value="male")
male_radio.pack()

female_radio = tk.Radiobutton(root, text="Female", variable=voice_selection, value="female")
female_radio.pack()

label3 = tk.Label(root, text="Select Speed")
label3.pack()


speed_scale = tk.Scale(root, from_=0.1, to=2, resolution=0.1, orient=tk.HORIZONTAL)
speed_scale.set(1)
speed_scale.pack()


def convert_text_to_speech():
    text = text_input.get()

    if voice_selection.get() == "male":
        engine.setProperty("voice",
                           "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0")
    else:
        engine.setProperty("voice", "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0")

    speed = speed_scale.get()
    engine.setProperty("rate", int(speed * 150))

    engine.say(text)
    engine.runAndWait()

    tts = gTTS(text=text)
    save_file = messagebox.askyesno(title="Save Audio File", message="Do you want to save the speech as an audio file?")
    if save_file:
        file_name = filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("MP3 Audio File", "*.mp3")])
        if file_name:
            tts.save(file_name)

convert_button = tk.Button(root, text="Convert to Speech", command=convert_text_to_speech)
convert_button.pack()
root.mainloop()


