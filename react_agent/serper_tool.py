import aiohttp # It is a library for making asynchronous HTTP requests.
from pydantic import BaseModel, Field # It is a library for data validation and settings management using python type annotations.
from langchain_core.tools import BaseTool # It is a class that provides a base implementation for tools.
from typing import Type, Any, Dict 
import requests 
import json 

class SerperSearchInput(BaseModel):
    query: str = Field(description="The search query.")

class SerperSearchTool(BaseTool):
    name: str = "serper_search"
    description: str = "Performs an internet search using Serper."
    args_schema: Type[BaseModel] = SerperSearchInput
    api_key: str

    def _call_serper(self, query: str) -> Dict[str, Any]:
        """Synchronous Serper search."""
        try:
            url = "https://google.serper.dev/search"
            payload = {
                "q": query,
                "location": "United Kingdom",
                "gl": "uk",
            }
            headers = {
                "X-API-KEY": self.api_key,
                "Content-Type": "application/json"
            }
            response = requests.post(url, headers=headers, json=payload)
            return response.json()
        except Exception as e:
            return {"Error in _call_serper": str(e)}
    
    def _run(self, query: str) -> Dict[str, Any]:
        """Synchronous internet search."""
        return self._call_serper(query)
    
    async def _arun(self, query: str) -> Dict[str, Any]:
        """Asynchronous internet search."""
        try:
            url = "https://google.serper.dev/search"
            payload = json.dumps({
                "q": query,
                "location": "United Kingdom",
                "gl": "uk",
            })
            headers = {
                "X-API-KEY": self.api_key,
                "Content-Type": "application/json"
            }
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as response:
                    return await response.json()
        except Exception as e:
            return {"Error in _arun": str(e)}