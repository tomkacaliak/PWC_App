import pandas as pd
from langchain_openai import ChatOpenAI
from file_path import path_to_DB
from sqlalchemy import create_engine
import os
from langchain_community.utilities import SQLDatabase
from prompt import query_prompt_template
from typing import TypedDict
from typing_extensions import Annotated
from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool
from langgraph.graph import START, StateGraph
from dotenv import load_dotenv

load_dotenv()

class State(TypedDict):
    question: str
    query: str
    result: str
    answer: str

class QueryOutput(TypedDict):
    """Generated SQL query."""

    query: Annotated[str, ..., "Syntactically valid SQL query."]

class App:
    def __init__(self):
        self.db = self.load_data()
        self.llm = ChatOpenAI(model="gpt-4o-mini", 
                              temperature=0, 
                              max_retries=3,
                              api_key=os.getenv("OPENAI_API_KEY"))
        
        self.graph = self.graph_bulider()
        
    def ask(self, question: str) -> str:
        """Ask a question to the system and get an answer."""
        state: State = {
            "question": question,
            "query": "",
            "result": "",
            "answer": ""
        }
        return self.graph.invoke(state)["answer"]
        
    def load_data(self) -> SQLDatabase:
        """Load data from a Excel file."""
        df =  pd.read_excel(path_to_DB)

        engine = create_engine('sqlite:///collection.db')
        df.to_sql('collection', con=engine, if_exists='replace', index=False)
        return SQLDatabase(engine)
    
    def write_query(self,state: State):
        """Generate SQL query to fetch information."""
        prompt = query_prompt_template.invoke(
            {
                "dialect": self.db.dialect,
                "top_k": 10,
                "table_info": self.db.get_table_info(),
                "input": state["question"],
            }
        )
        structured_llm = self.llm.with_structured_output(QueryOutput)
        result = structured_llm.invoke(prompt)
        return {"query": result["query"]}
    
    def execute_query(self,state: State):
        """Execute SQL query."""
        execute_query_tool = QuerySQLDatabaseTool(db=self.db)
        return {"result": execute_query_tool.invoke(state["query"])}
    
    def generate_answer(self, state: State):
        """Answer question using retrieved information as context."""
        prompt = (
            "Given the following user question, corresponding SQL query, "
            "and SQL result, answer the user question.\n\n"
            f"Question: {state['question']}\n"
            f"SQL Query: {state['query']}\n"
            f"SQL Result: {state['result']}"
        )

        response = self.llm.invoke(prompt)
        
        return {
            "answer": response.content,
            "result": state["result"],
            "query": state["query"],
        }
    
    def graph_bulider(self):
        graph_builder = StateGraph(State).add_sequence(
        [self.write_query, self.execute_query, self.generate_answer])
        graph_builder.add_edge(START, "write_query")
        return graph_builder.compile()

if __name__ == "__main__":
    app = App()
    
    answer = app.ask("Which currencies are used in the data?")
    print(answer)



