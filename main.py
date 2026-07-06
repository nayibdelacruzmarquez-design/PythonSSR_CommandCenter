import sys
import os

# Esto le asegura a Python que encuentre todas tus carpetas sin importar desde dónde lo ejecutes
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import CommandCenterApp

if __name__ == "__main__":
    app = CommandCenterApp()
    app.mainloop()