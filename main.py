# main.py
from agent import Agent
from dotenv import load_dotenv


def main():
    """
    The main entry point for the application.
    """
    load_dotenv()
    agent = Agent()
    goal = "Calculate 2 + 2 and then search for the result"
    agent.run(goal)


if __name__ == "__main__":
    main()
