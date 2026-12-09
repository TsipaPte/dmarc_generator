import os
import sys

from rich.panel import Panel
from rich import print as rprint

def clear_screen() -> None:
    platform = sys.platform

    if platform == "win32":
        os.system("cls")
    else:
        os.system("clear")

def rich_panel(text: str) -> None:
    panel = Panel(text)
    rprint(panel)
