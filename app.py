"""Root launcher delegating to the modular Flask backend application."""

from backend.app import create_app, main

app = create_app()

if __name__ == "__main__":
    main()
