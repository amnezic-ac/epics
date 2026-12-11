from src.utils import configuration
from tkinter import ttk
import tkinter as tk

# please read the online documentation: https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/index.html

def loadThemes(root: ttk.Frame) -> ttk.Style:
    style = ttk.Style(root)

    style.theme_create("MyTheme", parent="clam", settings={
        ".": { # base configuration
            "configure": {  # fixed configuration
                # "background": "#6d05b7",
                "background": "#e1f4f1",
                "foreground": "purple",
                "font": ("Segoe UI", 10),
            },
            "map": { # dynamic configuration

            }, 
        },
        "TButton": {
            "configure": {
                "background": "white",
                "foreground": "purple",
                "borderwidth": 5, # Width of the border around the outside of the button
                "highlightthickness": 5,
                "padding": (10, 5),
                "anchor": "center",
                # "justify": "center",
            },
            "map": {
                "background": [
                    ("active", "black"),
                ],
                "foreground": [
                    ("active", "purple"),
                ],
                "font": [
                    ("active", ["Segoe UI", 10, "underline"])
                ],
                "relief": [
                    ('pressed', 'sunken'),
                    ('active', 'raised'),
                    ('!pressed', 'flat')
                ],
            },
        },
        "Irreversible.TButton": {
            "configure": {
                "background": "red",
                "foreground": "black",
            }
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
    })

    return style
