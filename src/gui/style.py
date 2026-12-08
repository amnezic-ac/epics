from src.utils import configuration
from tkinter import ttk
import tkinter as tk

def loadThemes(root: ttk.Frame) -> ttk.Style:
    style = ttk.Style(root)

    style.theme_create("MyTheme", parent="clam", settings={
        ".": { # base configuration
            "configure": {  # fixed configuration
                "background": "#e1f4f1"
            },
            "map": { # dynamic configuration

            }, 
        },
        "TButton": {
            "configure": {
                "background": "#6d4aff",
                "foreground": "white",
                "borderwidth": 0, "padding": 8,

            },
            "map": {
                "background": [
                    ("pressed", "#ff0000"),
                    ("active", "#00ff00")
                ],
            },
        },
        "TNotebook": {
            "configure": {
                "tabmargins": [0, 0, 0, 0],
                "background": "#e1f4f1"
            },
        },
        "TNotebook.Tab": {
            "configure": {
                "background": "#e1f4f1"
            }
        },
        "Irreversible.TButton": {
            "map": {
                "background": [
                    ("pressed", "#ff0000"),
                    ("disabled", "#ffffff"),
                    ("active", "#0000ff")
                ]
            }
        }
    })

    return style
