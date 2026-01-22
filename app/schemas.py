from pydantic import BaseModel, Field
from datetime import datetime
from typing import List

class ChatCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

class MessageCreate(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
