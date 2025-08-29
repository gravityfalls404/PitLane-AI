import os
import logging
from datetime import datetime
from .Llm import llm_client
from dotenv import load_dotenv

# Use a custom handler for capturing verbose output
from langchain.callbacks.base import BaseCallbackHandler
from langchain_community.llms import OpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_sql_agent

# Load environment variables (e.g., DB_URI)
load_dotenv()

# --- Custom Logger Handler ---
class FileLoggerCallbackHandler(BaseCallbackHandler):
    """Callback handler to log all agent actions to a file."""

    def __init__(self, log_dir="logs", agent_name="sql_agent"):
        """Initializes the logger."""
        self.log_dir = log_dir
        self.agent_name = agent_name
        
        # Ensure the log directory exists
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Create a unique filename with a timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f"{self.agent_name}_{timestamp}.log"
        self.log_path = os.path.join(self.log_dir, log_filename)
        
        # Configure logging to write to the file
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_path)
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def on_tool_start(self, serialized_tool, input_str, **kwargs):
        """Called when a tool is about to be executed."""
        self.logger.info(f"Tool Start: {serialized_tool['name']}\nInput: {input_str}")

    def on_tool_end(self, output: str, **kwargs):
        """Called when a tool has finished running."""
        self.logger.info(f"Tool End\nOutput: {output}\n")
    
    def on_agent_action(self, action, **kwargs):
        """Called when agent takes an action."""
        self.logger.info(f"Agent Action: {action.log}")

    def on_agent_finish(self, finish, **kwargs):
        """Called when agent finishes."""
        self.logger.info(f"Agent Finish: {finish.log}")


# --- SQL Agent Class with Logging ---
class SqlAgent:
    def __init__(self) -> None:
        """Initializes the agent and its components."""
        db_uri = os.environ.get("DB_URI")
        if not db_uri:
            raise ValueError("DB_URI environment variable is not set.")
        
        db = SQLDatabase.from_uri(db_uri)
        llm = llm_client.get_llm_instance()
        
        toolkit = SQLDatabaseToolkit(db=db, llm=llm)
        
        # Initialize the custom callback handler
        self.logger_handler = FileLoggerCallbackHandler()
        
        self.agent_executor = create_sql_agent(
            llm=llm,
            toolkit=toolkit,
            verbose=True,
            callbacks=[self.logger_handler] # Pass the handler here
        )
    
    def invoke(self, query: str):
        """Invokes the agent with a given query."""
        self.logger_handler.logger.info(f"User Query: {query}")
        return self.agent_executor.invoke({"input": query})['output']

agent = SqlAgent()