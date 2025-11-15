# utils.py
import tkinter as tk
from tkinter import filedialog, messagebox
import datetime
import os

def save_text_to_file(parent, text: str, default_name: str = None):
    if not default_name:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        default_name = f"ai_content_{timestamp}.txt"
    file_path = filedialog.asksaveasfilename(parent=parent, defaultextension=".txt",
                                             initialfile=default_name,
                                             filetypes=[("Text files","*.txt"), ("All files","*.*")])
    if not file_path:
        return None
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Saved", f"Saved to {os.path.basename(file_path)}")
        return file_path
    except Exception as e:
        messagebox.showerror("Error saving", str(e))
        return None

def copy_to_clipboard(root: tk.Tk, text: str):
    try:
        root.clipboard_clear()
        root.clipboard_append(text)
        # keep it for a while
        root.update() 
        return True
    except Exception:
        return False

# Minimal dark-mode helper: apply colors to widgets that we control
def apply_dark_mode(root, widgets):
    # root: tk root window
    # widgets: dict with keys 'prompt_text', 'output_text', etc.
    root.configure(bg="#2b2b2b")
    for w in widgets.get("frames", []):
        try:
            w.configure(bg="#2b2b2b")
        except Exception:
            pass
    text_bg = "#1e1e1e"
    text_fg = "#dcdcdc"
    try:
        widgets["prompt_text"].configure(bg=text_bg, fg=text_fg, insertbackground=text_fg)
        widgets["output_text"].configure(bg=text_bg, fg=text_fg, insertbackground=text_fg)
    except Exception:
        pass

def apply_light_mode(root, widgets):
    root.configure(bg=None)
    try:
        widgets["prompt_text"].configure(bg="white", fg="black", insertbackground="black")
        widgets["output_text"].configure(bg="white", fg="black", insertbackground="black")
    except Exception:
        pass
