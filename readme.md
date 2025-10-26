Django + ChatterBot Terminal Chatbot
Overview

This project is a simple terminal-based chatbot built with Django and ChatterBot.
It uses a Django management command so you can chat directly through the terminal instead of a website.
The chatbot learns from short training examples and replies to greetings, questions, and small talk.

Features

Runs from the terminal using Django’s manage.py

Uses ChatterBot for AI-based responses

Stores chat data in a local SQLite database

Includes short custom training phrases

Supports reset option to clear previous training data

Prerequisites

Python 3.8 or 3.9

pip and virtualenv (recommended)

Installation Steps
# 1. Create and activate a virtual environment
python3 -m venv myenv
source myenv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download spaCy English model
python -m spacy download en_core_web_sm

# 4. Run initial migrations
python manage.py migrate

Project Structure
Assignment3/
├── manage.py
├── chatproj/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── chatapp/
    └── management/
        └── commands/
            └── chatbot_cli.py   ← main chatbot command file

How to Run the Chatbot
# (optional) reset the bot's database
python manage.py chatbot_cli --reset

# start chatting
python manage.py chatbot_cli


Example Output:

Bot ready. Type 'exit' to quit.

user: Good morning!
bot: I am doing very well, thank you for asking.
user: What's your name?
bot: You can call me DjangoCLI-Bot.
user: Bye
bot: Goodbye! It was nice chatting with you.

File: chatbot_cli.py (Summary)

Implements a Django BaseCommand class.

Initializes a ChatterBot with basic adapters.

Trains the bot with greetings and small-talk examples.

Provides a simple input loop for real-time chatting.

Includes comments explaining each section of the code.