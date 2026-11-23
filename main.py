"""Entry point of the E-commerce Product Recommender.

Run from the project folder:
    python3 main.py

Owner: Vincent (integration). Every GUI action runs inside App, which
catches unexpected errors and shows them as a message instead of crashing.
"""

import sys


def main() -> None:
    """Start the tkinter app, or explain clearly why it cannot start."""
    try:
        from src.gui.app import App
    except ImportError as error:
        print(f"Could not start the app: {error}")
        print("Did you run 'pip3 install -r requirements.txt' in the project folder?")
        sys.exit(1)

    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
