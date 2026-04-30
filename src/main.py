from modules.voice import speak, listen
from modules.chatbot import get_ai_response
from modules.commands import execute_command


def greet_user():
    speak("Hello! I am your AI Assistant. How can I help you today?")


def main():
    greet_user()

    while True:
        query = listen().lower()

        if not query:
            continue

        if "exit" in query or "quit" in query or "bye" in query:
            speak("Goodbye! Have a great day.")
            break

        # Execute system commands first
        if execute_command(query):
            continue

        # Otherwise use AI response
        response = get_ai_response(query)
        print(f"Assistant: {response}")
        speak(response)


if __name__ == "__main__":
    main()
