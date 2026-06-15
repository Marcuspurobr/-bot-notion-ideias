from notion_client import Client
from dotenv import load_dotenv
import os

load_dotenv()
notion = Client(auth=os.getenv("NOTION_TOKEN"))

def adicionar_card(ideia):
    notion.pages.create(
        parent={"database_id": os.getenv("NOTION_DATABASE_ID")},
        properties={
            "Nome": {
                "title": [{"text": {"content": ideia}}]
            },
            "Status": {
                "status": {"name": "Ideias"}
            }
        }
    )