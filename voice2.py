import tkinter as tk
from datetime import datetime
import speech_recognition as sr
import os


class VoiceNoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Note Taker")
        self.root.geometry("600x700")
        self.root.config(bg="#4bca51")

        self.filename = self.get_filename()

        # ---------------- Language Selection ----------------
        self.language_label = tk.Label(
            root,
            text="Select language for notes:",
            font=("Arial", 12, "bold"),
            bg="#4bca51",
            fg="white"
        )
        self.language_label.pack(pady=5)

        self.language_var = tk.StringVar(value="en-US")
        self.language_menu = tk.OptionMenu(root, self.language_var, "en-US", "hi-IN", "bn-BD")
        self.language_menu.config(width=15, font=("Arial", 12), relief="solid", bg="#e0f7fa")
        self.language_menu.pack(pady=10)

        # ---------------- Buttons ----------------
        self.record_button = tk.Button(
            root, text="🎤 Start Recording", command=self.take_voice_note,
            font=("Arial", 14), relief="solid", bg="#00796b", fg="white", width=20, height=2
        )
        self.record_button.pack(pady=10)

        self.view_button = tk.Button(
            root, text="📖 View Notes", command=self.view_notes,
            font=("Arial", 14), relief="solid", bg="#00796b", fg="white", width=20, height=2
        )
        self.view_button.pack(pady=10)

        self.delete_button = tk.Button(
            root, text="🗑 Delete Notes", command=self.delete_notes,
            font=("Arial", 14), relief="solid", bg="#00796b", fg="white", width=20, height=2
        )
        self.delete_button.pack(pady=10)

        self.exit_button = tk.Button(
            root, text="❌ Exit", command=self.root.quit,
            font=("Arial", 14), relief="solid", bg="#d32f2f", fg="white", width=20, height=2
        )
        self.exit_button.pack(pady=10)

        # ---------------- Notes Display ----------------
        self.notes_display = tk.Text(
            root, width=60, height=15, font=("Arial", 12),
            bg="#f1f1f1", fg="#212121", bd=2
        )
        self.notes_display.pack(pady=10)

    # Generate filename based on date
    def get_filename(self):
        date = datetime.now().strftime("%y-%m-%d")
        return f"notes_{date}.txt"

    # Record voice note
    def take_voice_note(self):
        recognizer = sr.Recognizer()
        mic = sr.Microphone()

        try:
            with mic as source:
                self.notes_display.insert(tk.END, "\n🎙 Listening...\n")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.record(source, duration=5)

            note = recognizer.recognize_google(audio, language=self.language_var.get())
            timestamp = datetime.now().strftime("%y-%m-%d %H:%M:%S")
            entry = f"{timestamp} - {note}\n"

            # Save to file
            with open(self.filename, "a", encoding="utf-8") as file:
                file.write(entry)

            # Show in display
            self.notes_display.insert(tk.END, "✅ " + entry)

        except Exception as e:
            self.notes_display.insert(tk.END, "\n⚠️ Could not process audio.\n")

    # View notes
    def view_notes(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as file:
                content = file.read()
            self.notes_display.delete("1.0", tk.END)
            self.notes_display.insert(tk.END, content)
        else:
            self.notes_display.insert(tk.END, "\n⚠️ No notes found.\n")

    # Delete notes
    def delete_notes(self):
        if os.path.exists(self.filename):
            os.remove(self.filename)
            self.notes_display.insert(tk.END, "\n🗑 Notes deleted.\n")
        else:
            self.notes_display.insert(tk.END, "\n⚠️ No notes to delete.\n")


# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceNoteApp(root)
    root.mainloop()
