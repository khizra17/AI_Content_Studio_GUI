# AI Content Studio - Desktop GUI Application

**AI Content Studio** is a Python-based desktop application that allows users to generate high-quality AI-written content across multiple formats with customizable tone, language, and word limit. Designed for productivity and ease of use, it integrates Google’s Generative AI models and provides a fully-featured GUI with advanced features like dark mode, history tracking, and seamless copy/save functionality.

---

## **Key Features**

* **Content Generation**: Generate professional content including Emails, Business Proposals, Blog Posts, Social Media posts, Cover Letters, and Summaries.
* **Customizable Tone & Language**: Choose between Professional, Friendly, Formal, and Casual tones, and multiple languages (English, Urdu, Hindi).
* **Word Limit Control**: Specify the desired word limit; the app intelligently enforces it with truncation notifications.
* **History Tracking**: Automatically saves all generated content with metadata (type, tone, language, timestamp) in a local SQLite database.
* **Copy & Save**: Easily copy generated text to clipboard or save it as a `.txt` file.
* **Dark/Light Mode**: Toggle between dark and light themes for comfortable usage.
* **Responsive UI**: Background threading ensures AI generation does not freeze the interface.

---

## **Technologies Used**

* **Python 3.11+**
* **Tkinter** for GUI
* **SQLite** for local history storage
* **Google Generative AI (`google.generativeai`)** for content generation
* **dotenv** for secure API key management
* **Threading** for responsive user interface

---

## **Project Structure**

```
AI_CONTENT_STUDIO_GUI/
│
├─ core/                 # Core application logic
│   ├─ ai_client.py      # AI API integration
│   ├─ history_db.py     # SQLite history management
│   ├─ utils.py          # Helper functions (save, copy, themes)
│   └─ __init__.py
│
├─ ui/                   # GUI components
│   ├─ gui.py
│   └─ __init__.py
│
├─ guipy/                # Main app entry and dependencies
│   ├─ main.py
│   ├─ requirements.txt
│   └─ __init__.py
│
└─ env/                  # Environment files & database
    └─ ai_content_history.db
```

---

## **Setup & Installation**

1. **Clone the repository**:

```bash
git clone <repository_url>
cd AI_CONTENT_STUDIO_GUI
```

2. **Install dependencies**:

```bash
pip install -r guipy/requirements.txt
```

3. **Set your API key** in a `.env` file:

```
API_KEY="your_google_genai_api_key_here"
```

4. **Run the application**:

```bash
python guipy/main.py
```

---

## **Usage**

1. Enter a topic or prompt in the text area.
2. Select content type, tone, language, and optionally set a word limit.
3. Click **Generate** to create content.
4. Copy to clipboard or save the output as a file.
5. View your **generation history** to access past content.
6. Toggle between **dark/light mode** for comfort.

---

## **Highlights / Achievements**

* Developed a **full-featured AI content generation tool** from scratch in Python.
* Implemented **threaded content generation** to keep the GUI responsive.
* Built **modular, maintainable code** with separate folders for GUI, core logic, and database.
* Integrated **dynamic features** like dark mode, multi-language support, word-limit enforcement, and history tracking.
* Designed for **scalability**: new content types or AI models can be added easily.

---

## **Skills Demonstrated**

* Python programming and OOP
* GUI development with Tkinter
* API integration and AI model usage
* Database management with SQLite
* Threading and responsive UI design
* Project structuring and modular architecture
