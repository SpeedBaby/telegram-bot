import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

CHART_STYLE = "seaborn-v0_8-darkgrid"
CHART_FIGSIZE = (10, 6)
CHART_DPI = 100
