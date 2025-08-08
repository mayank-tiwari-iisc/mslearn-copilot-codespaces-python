import os
import base64
from typing import Union
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

current_dir = dirname(abspath(__file__))
static_path = join(current_dir, "static")

app = FastAPI()
app.mount("/ui", StaticFiles(directory=static_path), name="ui")


# Added as part of the exercise from:
# https://learn.microsoft.com/en-us/training/modules/introduction-copilot-python/5-exercise-python-web-api
# Generate a Pydantic model for the request body
# This model allows for an optional 'length'
# parameter with a default value of 20
class Text(BaseModel):
    text: str


class Body(BaseModel):
    length: Union[int, None] = 20


@app.get('/')
def root():
    html_path = join(static_path, "index.html")
    return FileResponse(html_path)


@app.post('/generate')
def generate(body: Body):
    """
    Generate a pseudo-random token ID of twenty characters by default.
    Example POST request body:

    {
        "length": 20
    }
    """
    string = base64.b64encode(os.urandom(64))[:body.length].decode('utf-8')
    return {'token': string}


# Added as part of the exercise from:
# https://learn.microsoft.com/en-us/training/modules/introduction-copilot-python/5-exercise-python-web-api
# Create a FastAPI endpoint that accepts a POST request with a JSON body
# containing a single field called "text" and returns a checksum of the text
@app.post('/checksum')
def checksum(text: Text):
    """
    Calculate a checksum of the provided text. Example POST request body:

    {
        "text": "example text"
    }
    """
    checksum_value = sum(ord(char) for char in text.text) % 256
    return {'checksum': checksum_value}
