API_KEY = "your_api_key"

from openai import OpenAI
from rich.console import Console
from rich.markdown import Markdown

# Initialize client & console
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=API_KEY)
console = Console()

# Store the conversation
messages = []

console.print("[bold green]Chatbot is ready! Type 'exit' to quit.[/bold green]")

while True:
    # Get user input
    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        console.print("[bold red]Goodbye![/bold red]")
        break

    # Add user message to the conversation
    messages.append({"role": "user", "content": user_input})

    # Get model response
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=messages
    )

    # Extract and display the reply
    reply = response.choices[0].message.content
    console.print(Markdown(f"**Bot:** {reply}"))

    # Add bot reply to the conversation
    messages.append({"role": "assistant", "content": reply})
