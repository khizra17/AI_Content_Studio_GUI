# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
from core.ai_client import AIClient
from core.history_db import HistoryDB
from core.utils import save_text_to_file, copy_to_clipboard, apply_dark_mode, apply_light_mode
import threading

FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_TEXT = ("Segoe UI", 10)

class AIContentStudioGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Content Studio - GUI")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)

        # services
        self.ai = AIClient()           # wraps genai
        self.db = HistoryDB()         # sqlite history

        # state
        self.dark_mode = False

        # main layout frames
        self.main_frame = ttk.Frame(root, padding=12)
        self.main_frame.pack(fill="both", expand=True)

        # Title
        self.title_label = ttk.Label(self.main_frame, text="AI Content Studio", font=FONT_TITLE)
        self.title_label.pack(anchor="nw", pady=(0, 8))

        # Input frame (left) + controls (right)
        top_frame = ttk.Frame(self.main_frame)
        top_frame.pack(fill="x", pady=(0, 8))

        # Input area
        input_frame = ttk.Frame(top_frame)
        input_frame.pack(side="left", fill="both", expand=True)

        ttk.Label(input_frame, text="Enter Topic / Prompt:", font=FONT_LABEL).pack(anchor="w")
        self.prompt_text = tk.Text(input_frame, height=6, wrap="word", font=FONT_TEXT)
        self.prompt_text.pack(fill="both", expand=False, pady=6)

        # Controls under prompt
        controls_frame = ttk.Frame(input_frame)
        controls_frame.pack(fill="x", pady=(0,8))

        # Content type
        ttk.Label(controls_frame, text="Content Type:", font=FONT_LABEL).grid(row=0, column=0, sticky="w")
        self.content_type = ttk.Combobox(controls_frame, values=["Email", "Business Proposal", "Blog Post", "Social Media", "Cover Letter", "Summary"], state="readonly", width=20)
        self.content_type.current(0)
        self.content_type.grid(row=1, column=0, padx=(0,10), pady=4, sticky="w")

        # Tone
        ttk.Label(controls_frame, text="Tone:", font=FONT_LABEL).grid(row=0, column=1, sticky="w")
        self.tone_choice = ttk.Combobox(controls_frame, values=["Professional", "Friendly", "Formal", "Casual"], state="readonly", width=18)
        self.tone_choice.current(0)
        self.tone_choice.grid(row=1, column=1, padx=(0,10), pady=4, sticky="w")

        # Language
        ttk.Label(controls_frame, text="Language:", font=FONT_LABEL).grid(row=0, column=2, sticky="w")
        self.language_choice = ttk.Combobox(controls_frame, values=["English", "Urdu", "Hindi"], state="readonly", width=14)
        self.language_choice.current(0)
        self.language_choice.grid(row=1, column=2, padx=(0,10), pady=4, sticky="w")

        # Word limit
        ttk.Label(controls_frame, text="Word limit (optional):", font=FONT_LABEL).grid(row=0, column=3, sticky="w")
        self.word_limit_entry = ttk.Entry(controls_frame, width=10)
        self.word_limit_entry.grid(row=1, column=3, sticky="w")



        # Action buttons on the right
        action_frame = ttk.Frame(top_frame)
        action_frame.pack(side="right", fill="y", padx=6)

        self.generate_button = ttk.Button(action_frame, text="Generate", command=self.on_generate, width=18)
        self.generate_button.pack(pady=(0,6))

        self.copy_button = ttk.Button(action_frame, text="Copy Output", command=self.on_copy, width=18)
        self.copy_button.pack(pady=6)

        self.save_button = ttk.Button(action_frame, text="Save Output", command=self.on_save, width=18)
        self.save_button.pack(pady=6)

        self.history_button = ttk.Button(action_frame, text="View History", command=self.on_view_history, width=18)
        self.history_button.pack(pady=6)

        self.toggle_theme_button = ttk.Button(action_frame, text="Toggle Dark Mode", command=self.on_toggle_theme, width=18)
        self.toggle_theme_button.pack(pady=6)

        # Output area
        ttk.Label(self.main_frame, text="Generated Output:", font=FONT_LABEL).pack(anchor="w", pady=(6,0))
        self.output_frame = ttk.Frame(self.main_frame)
        self.output_frame.pack(fill="both", expand=True)

        self.output_text = tk.Text(self.output_frame, wrap="word", font=FONT_TEXT)
        self.output_text.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(self.output_frame, command=self.output_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.output_text.config(yscrollcommand=scrollbar.set)

        # small status bar
        self.status_var = tk.StringVar(value="Ready")
        status = ttk.Label(self.main_frame, textvariable=self.status_var, anchor="w")
        status.pack(fill="x", pady=(6,0))

    

    def on_generate(self):
        prompt = self.prompt_text.get("1.0", tk.END).strip()
        content_type = self.content_type.get()
        tone = self.tone_choice.get()
        language = self.language_choice.get()
        word_limit = self.word_limit_entry.get().strip()

        if not prompt:
            messagebox.showwarning("Input required", "Please enter a topic or prompt.")
            return

        # construct prompt
        full_prompt = f"Write a {content_type} in a {tone} tone.\nTopic: {prompt}\nLanguage: {language}\n"
        if word_limit.isdigit():
            full_prompt += f"Limit the response to about {word_limit} words.\n"

        # Disable Generate button while generating
        self.generate_button.config(state="disabled")
        self.status_var.set("Generating...")
        self.root.update_idletasks()

        # run generation in separate thread
        thread = threading.Thread(target=self._generate_thread, args=(full_prompt, word_limit, content_type, tone, language))
        thread.start()

    def _generate_thread(self, full_prompt, word_limit, content_type, tone, language):
        try:
            text_output = self.ai.generate(full_prompt)

            # update GUI in main thread, pass word_limit
            self.root.after(0, self._update_output, text_output, content_type, tone, language, word_limit)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Generation error", str(e)))
            self.root.after(0, lambda: self.status_var.set("Error during generation."))


    def _update_output(self, text_output, content_type, tone, language, word_limit=None):
        # enforce word limit if provided
        truncated = False
        if word_limit and word_limit.isdigit():
            max_words = int(word_limit)
            words = text_output.split()
        if len(words) > max_words:
            text_output = " ".join(words[:max_words])
            truncated = True

        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, text_output)

        # save to history
        self.db.add(content_type=content_type, tone=tone, language=language,
                prompt=self.prompt_text.get("1.0", tk.END).strip(),
                response=text_output)

        # update status bar
        status_msg = "Generated and saved to history."
        if truncated:
            status_msg += f" (Output truncated to {word_limit} words.)"
        self.status_var.set(status_msg)
        self.generate_button.config(state="normal")


    def on_copy(self):
        text = self.output_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showinfo("Nothing to copy", "There is no generated text to copy.")
            return
        ok = copy_to_clipboard(self.root, text)
        if ok:
            messagebox.showinfo("Copied", "Output copied to clipboard.")
        else:
            messagebox.showwarning("Copy failed", "Could not copy to clipboard.")

    def on_save(self):
        text = self.output_text.get("1.0", tk.END)
        if not text.strip():
            messagebox.showinfo("Nothing to save", "There is no generated text to save.")
            return
        save_text_to_file(self.root, text)

    def on_view_history(self):
        items = self.db.list_recent(100)
        # show in new window
        win = tk.Toplevel(self.root)
        win.title("Generation History")
        win.geometry("800x500")
        frame = ttk.Frame(win, padding=8)
        frame.pack(fill="both", expand=True)

        cols = ("id", "timestamp", "type", "tone", "language")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="browse")
        tree.heading("id", text="ID")
        tree.heading("timestamp", text="Timestamp")
        tree.heading("type", text="Type")
        tree.heading("tone", text="Tone")
        tree.heading("language", text="Language")
        tree.column("id", width=40, anchor="center")
        tree.pack(fill="both", expand=True, side="left")

        for it in items:
            tree.insert("", "end", values=(it["id"], it["timestamp"], it["content_type"], it["tone"], it["language"]))

        # detail box
        detail = tk.Text(frame, width=40)
        detail.pack(fill="both", expand=True, side="right")
        def on_select(event):
            sel = tree.selection()
            if not sel:
                return
            item = tree.item(sel[0])
            iid = item["values"][0]
            # find record
            for r in items:
                if r["id"] == iid:
                    detail.delete("1.0", tk.END)
                    detail.insert(tk.END, f"Timestamp: {r['timestamp']}\nType: {r['content_type']}\nTone: {r['tone']}\nLanguage: {r['language']}\n\nPrompt:\n{r['prompt']}\n\nResponse:\n{r['response']}")
                    break
        tree.bind("<<TreeviewSelect>>", on_select)

    def on_toggle_theme(self):
        self.dark_mode = not self.dark_mode
        widgets = {"prompt_text": self.prompt_text, "output_text": self.output_text, "frames": [self.main_frame, self.output_frame]}
        if self.dark_mode:
            apply_dark_mode(self.root, widgets)
            self.status_var.set("Dark mode ON")
        else:
            apply_light_mode(self.root, widgets)
            self.status_var.set("Light mode ON")

