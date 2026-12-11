import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import filedialog as fd
from src.gui.components.event import makeEventFrame
from src.gui.components.todo import makeTodoFrame
from src.backend.components.calendar import Calendar
import uuid
from src.utils import logging

# arbitratry value
MAIN_COLUMNS_COUNT = 3
MAIN_ROWS_COUNT = 4 * 5

def export(calendar: Calendar, notebook):
    if (not calendar):
        logging.warning(f"[Calendar {calendar.uid}] User attempted to add a None calendar object")
        return None

    file_path = fd.asksaveasfilename(
        defaultextension=".ics",
        filetypes=[("ICal files", "*.ics"), ("Text files", "*.txt"), ("All files", "*.*")],
        title="Save File"
    )

    # save the calendar only if a file has been selected
    if file_path:
        with open(file_path, 'w') as f:
            # calendar does not have any categories
            f.write(str(calendar))
            logging.info(f"[Calendar {calendar.uid}] Calendar successfully saved with {len(calendar.components)} component(s)")
    else:
        logging.warning(f"[Calendar {calendar.uid}] Save operation cancelled.")

def addComponent(notebook, id_, calendarTitle, components, name):
    logging.debug(f"[Calendar {id_}] User began to add an {name} to {calendarTitle.get()} calendar")
    holder = {}
    frame = None
    
    match name:
        case "event":
            frame = makeEventFrame(notebook, holder, id_)
        case "task":
            frame = makeTodoFrame(notebook, holder, id_)
        case "journal":
            raise Exception(f"Not implemented yet")
        case _:
            raise Exception(f"name arg should be \"event\", \"todo\" or \"journal\"")
    
    notebook.add(frame, text=f"New {name}")
    components.append(holder)
    notebook.select(frame)
    def updateSummary(event):
        notebook.tab(frame, text=holder["titleEntry"].get())
    holder["titleEntry"].bind('<KeyRelease>', updateSummary)


def makeCalendarFrame(root: tk.Frame, holder: dict) -> ttk.Frame:
    id_ = uuid.uuid4()
    logging.debug(f"[Calendar {id_}] User opened a calendar creation frame")
    notebook = ttk.Notebook(root)
    # list containing all components of the calendar
    components = []

    # frame that will contain feature buttons
    main = ttk.Frame(notebook)
    for i in range(MAIN_COLUMNS_COUNT):
        main.columnconfigure(i, weight=1, uniform="cols")
    # for i in range(MAIN_ROWS_COUNT):
    #     main.rowconfigure(i, weight=1, uniform="rows")

    # frame for letting the user type the calendar name
    calendarTitleFrame =  ttk.LabelFrame(main, text="Calendar name")
    calendarTitleFrame.columnconfigure(0, weight=1)
    calendarTitle = tk.StringVar()
    calendarTitleEntry = ttk.Entry(calendarTitleFrame, textvariable=calendarTitle)
    calendarTitleEntry.grid(sticky="nsew")
    calendarTitleFrame.grid(row=0, column=1, sticky="nsew")

    # let the user open a new event
    # addButton = ttk.Button(main, text="Add a new event", command=lambda: addEvent(notebook, id_, calendarTitle, components), takefocus=False)
    eventButton = ttk.Button(main, text="Add a new event", command=lambda: addComponent(notebook, id_, calendarTitle, components, "event"), takefocus=False)
    eventButton.grid(row=1, column=1, sticky="nsew")
    todoButton = ttk.Button(main, text="Add a new task", command=lambda: addComponent(notebook, id_, calendarTitle, components, "task"), takefocus=False)
    todoButton.grid(row=2, column=1, sticky="nsew")


    notebook.add(main, text="Main")

    # let the user clear the calendar
    def clearCalendar():
        logging.debug(f"[Calendar {id_}] User attempt to clear {calendarTitle.get()} calendar")
        if (len(components) == 0):
            logging.warn(f"[Calendar {id_}] User attempted to clear an empty calendar ({calendarTitle.get()})")
            return
        confirmation = messagebox.askyesno(
            message=f"Are you sure to reset {calendarTitle.get()} calendar ?",
            icon="question",
            title="Confirm"
        )
        if (not confirmation):
            logging.warn(f"[Calendar {id_}] User cancelled {calendarTitle.get()} clear ({id_})")
            return
        components.clear() 
        tabs = notebook.tabs()
        for i in range(len(tabs)-1, 0, -1):
            notebook.forget(i)
        logging.debug(f"[Calendar {id_}] User cleared {calendarTitle.get()} calendar")
    clearButton = ttk.Button(main, text="Clear the calendar", command=clearCalendar, takefocus=False, style="Irreversible.TButton")
    clearButton.grid(row=7, column=1, sticky="nsew")

    def exportCalendar():
        calendar = Calendar(id_)
        for holder in components:
            component = holder["getValue"]()
            # the component does not have any categories
            if (component):
                calendar.add_component(component)
        if (calendar.components == []):
            logging.warn(f"[Calendar {id_}] User tried to export an empty calendar")
            return None
        export(calendar, notebook)
    exportButton = ttk.Button(main, text="Create calendar", command=exportCalendar, takefocus=False)
    exportButton.grid(row=8, column=1, sticky="nsew")

    return notebook