from discord import Bot
from sqlmodel import create_engine, SQLModel
from models import Mute, Ban, Warn

class Nyte(Bot):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.engine = create_engine("sqlite:///database.db")
        SQLModel.metadata.create_all(self.engine)

    async def on_ready(self):
        print(f"Logged in as {self.user}")