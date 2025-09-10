# SQL Query Assistant with LLM

This project is an interactive Python application that allows users to ask natural language questions about a dataset stored in Excel. The system automatically generates SQL queries using a large language model (LLM), executes them on a local SQLite database, and returns a natural language answer based on the query results.

---

## Features

- Load data from an Excel file into a SQLite database.
- Convert natural language questions into SQL queries using GPT-4o-mini.
- Execute SQL queries and retrieve results.
- Generate human-readable answers based on SQL results.
- Workflow managed using a state graph:  
  **Question → Generate SQL → Execute SQL → Generate Answer**.

---

## Requirements

- Python 3.10+
- [pandas](https://pandas.pydata.org/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [LangChain](https://www.langchain.com/)
- [LangChain Community Tools](https://pypi.org/project/langchain-community/)
- [LangGraph](https://github.com/your-repo/langgraph) (custom workflow library)
- OpenAI API key

Install dependencies:

```bash
pip install pandas sqlalchemy python-dotenv langchain langchain-community langgraph openai
```

---

## Setup

1. Clone the repository:

```bash
git clone <repository_url>
cd <repository_folder>
```

2. Add your OpenAI API key to a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

3. Specify the path to your Excel database in `file_path.py`:

```python
path_to_DB = "path/to/your/database.xlsx"
```

---

## Usage

Run the application:

```bash
python app.py
```

Example usage in Python:

```python
from app import App

app = App()
answer = app.ask("List the top 5 clients with the highest total accrual amounts.")
print(answer)
```

The system will:

1. Generate a SQL query for your question.
2. Execute the SQL query against the SQLite database.
3. Return a natural language answer based on the query results.

---

## Project Structure

```
.
├── app.py                  # Main application
├── file_path.py            # Path to your Excel database
├── prompt.py               # SQL query prompt template
├── collection.db           # SQLite database (generated)
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── README.md               # Project documentation
```

---

## Notes

- Uses structured output mode for GPT to generate valid SQL queries.
- Database is overwritten each time the app runs.
- Supports Excel files with tabular data that can be directly mapped to SQL.

---

## License

MIT License

