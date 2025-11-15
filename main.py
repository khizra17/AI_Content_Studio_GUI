import sys
import os

# Add project root to sys.path so ui and core modules can be found
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import tkinter as tk
from ui.gui import AIContentStudioGUI

def main():
    root = tk.Tk()
    app = AIContentStudioGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

