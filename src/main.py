from src.agent import Agent

def run():
    agent = Agent()
    print("🔥 2M's LLM Agent — type 'exit' to quit.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        reply = agent.chat(user_input)
        print("AI:", reply)

if __name__ == "__main__":
    run()
