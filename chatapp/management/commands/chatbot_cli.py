from django.core.management.base import BaseCommand
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import os


class Command(BaseCommand):
    help = "Run a simple terminal chat client backed by ChatterBot."

    def add_arguments(self, parser):
        # Optional flag to reset the bot database
        parser.add_argument('--reset', action='store_true', help='Reset bot storage.')

    def handle(self, *args, **options):
        # If user runs with --reset, delete the old bot database file
        if options.get('reset'):
            try:
                os.remove('chatterbot.sqlite3')
                self.stdout.write(self.style.WARNING('Reset chatterbot.sqlite3'))
            except FileNotFoundError:
                pass

        # Initialize ChatterBot with basic logic adapters
        bot = ChatBot(
            'DjangoCLI-Bot',
            storage_adapter='chatterbot.storage.SQLStorageAdapter',
            database_uri='sqlite:///chatterbot.sqlite3',
            logic_adapters=[
                'chatterbot.logic.BestMatch',
                'chatterbot.logic.MathematicalEvaluation',
                'chatterbot.logic.TimeLogicAdapter'
            ],
            read_only=False,
        )

        # Train the bot with some basic conversations
        trainer = ListTrainer(bot)
        trainer.train([
            # greetings
            "Hi",
            "Hello! How can I help you today?",
            "Good morning!",
            "Good morning! How are you doing?",
            "Good evening!",
            "Good evening to you too!",
            "Hey there!",
            "Hey! Nice to see you.",
            
            # small talk
            "How are you?",
            "I'm doing well, thank you for asking. How about you?",
            "I'm fine, thanks!",
            "That's great to hear!",
            "What's your name?",
            "You can call me DjangoCLI-Bot.",
            "Where are you from?",
            "I live inside this terminal, built with Django and ChatterBot.",
            
            # fun or random
            "Do you like hats?",
            "I don't have preferences, but I can talk about hats!",
            "Tell me a joke.",
            "Why did the computer show up late to work? It had a hard drive!",
            "Can you do math?",
            "Sure, I can try some basic math expressions!",
            "What time is it?",
            "I can tell time using my internal logic adapter.",
            
            # polite endings
            "Thank you",
            "You're welcome!",
            "Bye",
            "Goodbye! It was nice chatting with you.",
        ])

        self.stdout.write(self.style.SUCCESS("Bot ready. Type 'exit' to quit.\n"))

        # main chat loop
        while True:
            try:
                user_input = input("user: ").strip()
                if user_input.lower() in {"exit", "quit"}:
                    print("bot: Goodbye!")
                    break
                response = bot.get_response(user_input)
                print(f"bot: {response}")
            except (KeyboardInterrupt, EOFError):
                # graceful exit on Ctrl+C or Ctrl+D
                print("\nbot: Goodbye!")
                break
