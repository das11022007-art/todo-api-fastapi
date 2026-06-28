
from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI app object
app = FastAPI()

# Todo_list API
todo_list=[]

class Todo_API(BaseModel):
    id : int
    name : str
    complete : bool

@app.post("/add_todo") #Post Request
def create_todo(todo : Todo_API):
    todo_list.append(todo)
    return {"Message": "Todo added successfully", "Todo_list" : todo_list}

@app.get("/add_todo") #Get Request
def get_todo():
    return { "Todo_list" : todo_list}

@app.put("/update_todo/{index}") #Put Request
def update_todo(index : int, todo : Todo_API):
    if index < len(todo_list):
        todo_list[index] = todo
        return {"Message": "Todo updated successfully", "Todo_list" : todo_list}
    else:
        return {"Message": "Invalid index"}


@app.delete("/delete_todo/{index}")
def delete_todo(index: int):
        if index < len(todo_list):
            todo_list.pop(index)
            return {"Message": "Todo deleted successfully", "Todo_list": todo_list}
        return {"Message": "Invalid index"}    
