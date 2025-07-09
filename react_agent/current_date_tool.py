from langchain_core.tools import BaseTool
import datetime


class CurrentDateTool(BaseTool):
    name: str = "current_date"
    description: str = "Returns the current date in DD/MM/YYYY format."

    def _run(self) -> str:
        "Synchronous current date lookup."
        now = datetime.datetime.now()
        return now.strftime("%d/%m/%Y")
    
    def _arun(self) -> str:
        "Asynchronous current date lookup."
        now = datetime.datetime.now()
        return now.strftime("%d/%m/%Y")


