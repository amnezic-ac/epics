# from src.backend.components.calendar import Calendar
from src.gui.imports import *
from src.gui.components import calendar
from src.utils import exportConfigToJSONFile
from src.gui.style import loadThemes

# for testing only
##################

def main():
    logging.debug(f"New session activated")

    root = tk.Tk()
    # style.theme_use(configuration["general"]["style"])
    style = loadThemes(root)
    style.theme_use("MyTheme")

    root.rowconfigure(0, weight=1)
    root.columnconfigure(0, weight=1)


    dico = {}
    frame = calendar.makeCalendarFrame(root, dico)
    frame.grid(row=0, column=0, sticky="nsew")
    root.mainloop()

    exportConfigToJSONFile("configuration.json", configuration)
    logging.debug(f"Session ended")

main()