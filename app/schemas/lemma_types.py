from typing import Optional, List, Dict
from pydantic import BaseModel, Field

class LemmaInput(BaseModel):
    phrase:str
    lemma:str | None = None

class LemmaOutput(BaseModel):
    lemma:str
    phrase:str

class InputObject(BaseModel):
    list:List[LemmaInput]