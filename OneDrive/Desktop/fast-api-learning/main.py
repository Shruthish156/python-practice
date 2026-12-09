#welcome to the world of fast api

"""fast api : it is a python framework is use to build on api (backend application)
application programing interface"""

"""api : api means it is a appplication programing interface that allow two different software application to communicate
and exchange the data with each other"""

#WORKFLOW
"""
FRONTED(application 1)------------->api request------------->BACKEND(processing the data)
                                                                          |
FRONTED(result)<--------------------api response<-------------------------     
"""
from fastapi import FastAPI
app=FastAPI()

data={"name":"shruthisha",
    "age":20,
    "place":"Shivamogga"}

@app.get("/message")
def first_message():
    return {"message": "welcome to the world of fastapi"}

@app.get("/college")
def college_name():
    return "sirmvit"

@app.get("/branch")
def branch_name():
    return "AIML"

@app.get("/subjects")
def sub_name():
    return ["DSA","OS","OOPS","LLM","RAG"]

@app.get("/data")
def student_data():
    return data


