from dotenv import load_dotenv
from os import getenv

load_dotenv(".env")

BOT_TOKEN = getenv("BOT_TOKEN")
MP_TOKEN = getenv("MP_TOKEN")
DATABASE_URI = getenv("DATABASE_URI", "sqlite:///database.db")
CARGO_GESTOR_ID = int(getenv("CARGO_GESTOR_ID"))
CANAL_LOJA_ID = int(getenv("CANAL_LOJA_ID"))