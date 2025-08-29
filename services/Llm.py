from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

class Llm:
    def __init__(self) -> None:
        self.llm = init_chat_model(
            model="claude-sonnet-4-20250514",
            temperature=0,  # Consistent SQL generation
            max_tokens=2000,  # Adjust based on query complexity
            timeout=30  # Set reasonable timeout for responsiveness
        )

    def get_llm_instance(self):
        return self.llm
    

llm_client = Llm()