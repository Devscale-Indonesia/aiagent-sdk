from dataclasses import dataclass

from agents import Agent, RunContextWrapper, Runner, function_tool
from dotenv import load_dotenv

from app.llm_models import model

load_dotenv()


@dataclass
class UserContext:
    id: str


@function_tool
def get_user_info(wrapper: RunContextWrapper[UserContext]):
    return {
        "uid": wrapper.context.id,
        "name": "Reza Rinaldi",
        "address": "Gang Alpukat no 44, Malang",
    }


agent = Agent(
    "assistant",
    instructions="You are a helpful agent, always answer with good energy!",
    model=model,
    tools=[get_user_info],
)

if __name__ == "__main__":
    user_info = UserContext(id="id123")

    user_input = input("Enter your message: ")
    runner = Runner.run_sync(agent, input=user_input, max_turns=20, context=user_info)
    print(runner.final_output)
