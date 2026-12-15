from fastmcp import FastMCP
import os
import tempfile
import json
import sqlite3

mcp = FastMCP(name="Expense Tracker")

DB_PATH = os.getenv(
    "DB_PATH",
    os.path.join(tempfile.gettempdir(), "expenses.db")
)

def init_db():
    with sqlite3.connect(DB_PATH) as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
        id integer primary key autoincrement,
        date text not null,
        amount real not null,
        category text not null,
        subcategory text default '',
        note text default '')
        """)

init_db()

@mcp.tool
def add_expense(date, amount, category, subcategory="", note=""):
    """add the expenses to the database"""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            "insert into expenses(date, amount, category, subcategory, note) values (?,?,?,?,?)",
            (date, amount, category, subcategory, note)
        )
        return {
            "status" : "ok",
            "id" : cur.lastrowid
        }

@mcp.tool
def list_expenses(start_date, end_date):
    "list out the expense form - to date"
    with sqlite3.connect(DB_PATH) as c:
        c.row_factory = sqlite3.Row

        cur = c.execute(
            """select id, date, amount, category, subcategory, note 
            from expenses 
            where date between? and? 
            order by id asc""",
            (start_date, end_date)
        )

        return [dict(row) for row in cur.fetchall()]


@mcp.tool
def summarise_expense(start_date, end_date, category=None):
    """summarise the expense and give a detail report fo the summarization"""
    with sqlite3.connect(DB_PATH) as c:
        c.row_factory = sqlite3.Row

        query = (
            """select category, sum(amount) as total_amount
            form expenses
            where date between? and?
            """
        )
        params = [start_date, end_date]

        if category:
            query += " and category = ?"
            params.append(category)

        query += " group by category order by category asc"
        cur = c.execute(query, params)
        return[dict(row)for row in cur.fetchall()]
        
@mcp.resource("info://server")
def system_info():
    """get the system information"""
    info = {
        "name" : "Expense tracker",
        "version": "1.0.0",
        "description": "A simple expense tracker application built using FastMCP",
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport = "http", host="0.0.0.0", port=8000)
