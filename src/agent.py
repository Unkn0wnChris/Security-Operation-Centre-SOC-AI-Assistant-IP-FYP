import json 
from src.ollama_client import ollama_query
from typing import List, Dict, Any 

class Tool:
    name: str = ""


    def run() -> str:
        raise NotImplementedError("Tool must implement run()")
    

