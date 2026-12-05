from fastapi import FastAPI
from fastapi import Form
from fastapi import Request
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
from starlette.responses import FileResponse 
from typing import TypedDict, NotRequired
from pymongo import MongoClient
from pymongo.collection import Collection
from bson import ObjectId
from pydantic import BaseModel
import requests
import urllib
import tracemalloc
import os
import random
import string
from fastapi.responses import RedirectResponse

class Movie(TypedDict):
    _id: NotRequired[ObjectId]
    url: str
    shortend: str

def rgenerator(N: int):
    return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(N))
 

tracemalloc.start()

app = FastAPI()


@app.get("/")
async def read_index():
    return FileResponse('static/index.html')



load_dotenv()
uri = os.getenv("URL")
baseurl = os.getenv("localhost")
# Establishing connection
try:
    client: MongoClient = MongoClient(uri)
    database = client["URLS"]
    collection = database["data"]
except ConnectionFailure as e:
    print("Could not connect to MongoDB")
    print(e)


@app.get("/submit/")
async def submit(request : Request):
    given_url = str(request['query_string'][str(request['query_string']).find("furl=")+3:])
    original_url = urllib.parse.unquote(given_url[2:-1])
    text = rgenerator(5)
    try:
        inserted = collection.insert_one(Movie(url=original_url, shortend= text))
        return baseurl + text
    except Exception as e:
        print(e)

    
@app.get("/{alias}")
async def redirect_typer(alias : str):
    try:
        x = collection.find_one({"shortend" : alias})
        print(x)
        return RedirectResponse(x["url"])
    except Exception as e:
        print(e)
        print("not shortened yet")