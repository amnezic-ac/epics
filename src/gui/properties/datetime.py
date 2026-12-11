from src.gui.imports import *
from datetime import date, datetime
import tkcalendar as tkc
from src.backend.properties.datetime import *
from src.backend.datatypes import *
from TkToolTip import ToolTip

def makeDurationFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    frame = ttk.Frame(root)

    label = ttk.Label(frame, text="")
    label.grid(row=0, column=0)

    def checkInput(value: str, scale: str) -> bool:
        if (value.strip() == ""):
            return True
        numericalValue = None
        try:
            numericalValue = int(value)
            return numericalValue >= 0 and numericalValue <= configuration["duration"][f"{scale}-max"]
        except:
            return False

    weekSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=configuration["duration"]["week-max"],
        width=2,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(checkInput), "%P", "week")
    )
    weekSpinbox.grid(row=0, column=1)
    weekLabel = ttk.Label(frame, text=configuration["duration"]["week-text"])
    weekLabel.grid(row=0, column=2)
    daySpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=configuration["duration"]["day-max"],
        width=2,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(checkInput), "%P", "day")
    )
    daySpinbox.grid(row=0, column=3)
    dayLabel = ttk.Label(frame, text=configuration["duration"]["day-text"])
    dayLabel.grid(row=0, column=4)
    hourSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=configuration["duration"]["hour-max"],
        width=2,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(checkInput), "%P", "hour")
    )
    hourSpinbox.grid(row=0, column=5)
    hourLabel = ttk.Label(frame, text=configuration["duration"]["hour-text"])
    hourLabel.grid(row=0, column=6)
    minuteSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=configuration["duration"]["minute-max"],
        width=2,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(checkInput), "%P", "minute")
    )
    minuteSpinbox.grid(row=0, column=7)
    minuteLabel = ttk.Label(frame, text=configuration["duration"]["minute-text"])
    minuteLabel.grid(row=0, column=8)
    secondSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=configuration["duration"]["second-max"],
        width=2,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(checkInput), "%P", "second")
    )
    secondSpinbox.grid(row=0, column=9)
    secondLabel = ttk.Label(frame, text=configuration["duration"]["second-text"])
    secondLabel.grid(row=0, column=10)

    def addTime():
        hourSpinbox.grid()
        hourLabel.grid()
        minuteSpinbox.grid()
        minuteLabel.grid()
        secondSpinbox.grid()
        secondLabel.grid()
    propertyHolder["addTime"] = addTime
    
    def removeTime():
        hourSpinbox.grid_remove()
        hourLabel.grid_remove()
        minuteSpinbox.grid_remove()
        minuteLabel.grid_remove()
        secondSpinbox.grid_remove()
        secondLabel.grid_remove()
    propertyHolder["removeTime"] = removeTime

    def getDuration():
        week = weekSpinbox.get()
        day = daySpinbox.get()
        hour = hourSpinbox.get()
        minute = minuteSpinbox.get()
        second = secondSpinbox.get()

        if ([week, day, hour, minute, second] == [""] * 5):
            return None

        try:
            duration = Duration(
                int(week) if week != "" else 0,
                int(day) if day != "" else 0,
                int(hour) if hour != "" else 0,
                int(minute) if minute != "" else 0,
                int(second) if second != "" else 0
            )
            return duration
        except:
            logging.debug(f"[Component {componentId}] Unable to create duration object")
            return None
    propertyHolder["getDuration"] = getDuration

    return frame

def makeDtFrame(root, typename: str, valueHolder: dict, componentId) -> ttk.Frame:
    frame = ttk.Frame(root)
    timestamp = datetime.now()

    if (typename not in ["start", "end", "created", "completed", "due"]):
        logging.error(f"[Component {componentId}] {typename} is not a valid typename value for datime frame creation (should be \"start\", \"end\", \"created\", \"completed\" or \"due\")")

    labeltext = "From " if typename == "start" else ""
    label = ttk.Label(frame, text=labeltext)
    label.grid(row=0, column=0)

    dateEntry = tkc.DateEntry(
        frame,
        selectmode="day",
        date_pattern="y/mm/dd"
    )
    dateEntry.grid(row=0, column=1)
    # line below is mandatroy: let the calendar be clickable even if there is a widget below it on the z-axis
    dateEntry._top_cal.lift()

    # check that user inpput for spinboxes are valid
    def validateSpinboxInputWhenKey(max, text):
        if (not text):
            return True
        if (text and len(text) > 2):
            return False
        try:
            tmp = int(text)
            return tmp >= 0 and tmp <= max
        except:
            return False

    timelabel = ttk.Label(frame, text=" at ")
    hour = tk.StringVar(value="0")
    hourSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=23,
        increment=1,
        width=3,
        textvariable=hour,
        wrap=True,
        validate="key", # this line and the one below ensure that what is typed in the keyboard is a valid value
        validatecommand=(frame.register(lambda t: validateSpinboxInputWhenKey(23, t)), "%P")
    )
    hourLabel = ttk.Label(frame, text="h ")
    minute = tk.StringVar(value="0")
    minuteSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=59,
        increment=1,
        width=3,
        textvariable=minute,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(lambda t: validateSpinboxInputWhenKey(59, t)), "%P")
    )
    minuteLabel = ttk.Label(frame, text="m ")
    second = tk.StringVar(value="0")
    secondSpinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=59,
        increment=1,
        width=3,
        textvariable=second,
        wrap=True,
        validate="key",
        validatecommand=(frame.register(lambda t: validateSpinboxInputWhenKey(59, t)), "%P")
    )
    secondLabel = ttk.Label(frame, text="s")

    # let a datetime got time or not
    state = tk.BooleanVar(value=configuration["general"]["timestate"])
    def addTime():
        timelabel.grid(row=0, column=2)
        hourSpinbox.grid(row=0, column=3)
        hourLabel.grid(row=0, column=4)
        minuteSpinbox.grid(row=0, column=5)
        minuteLabel.grid(row=0, column=6)
        secondSpinbox.grid(row=0, column=7)
        secondLabel.grid(row=0, column=8)
        state.set(value=True)
    valueHolder[f"{typename}-addTime"] = addTime
    def removeTime():
        timelabel.grid_remove()
        hourSpinbox.grid_remove()
        hourLabel.grid_remove()
        minuteSpinbox.grid_remove()
        minuteLabel.grid_remove()
        secondSpinbox.grid_remove()
        secondLabel.grid_remove()
        state.set(value=False)
    valueHolder[f"{typename}-removeTime"] = removeTime


    def getDT():
        try:
            tmp = datetime(
                year = int(dateEntry.get_date().strftime("%Y")),
                month = int(dateEntry.get_date().strftime("%m")),
                day = int(dateEntry.get_date().strftime("%d")),
                hour = int(hour.get()),
                minute = int(minute.get()),
                second = int(second.get())
            )
            dt = MyDateTime(tmp, dttype=typename, gotTime=state.get())
            return dt
        except:
            logging.error(f"[Component {componentId}] Unable to create the {typename} timestamp")
            return None
    valueHolder[f"{typename}-getDt"] = getDT

    return frame

def makeStartToEnd(root: ttk.Frame, valueHolder: dict, componentId) -> ttk.Frame:
    frame = ttk.Frame(root)

    for i in range(5):
        frame.columnconfigure(i, weight=1, uniform="cols")
    frame.columnconfigure(2, weight=0)

    for i in range(2):
        frame.rowconfigure(i, weight=1, uniform="rows")

    dtStartFrame = makeDtFrame(frame, "start", valueHolder, componentId)
    dtStartFrame.grid(row=0, rowspan=2, column=0, columnspan=2, sticky=[tk.E, tk.N])

    dtEndFrame = makeDtFrame(frame, "end", valueHolder, componentId)
    dtEndFrame.grid(row=0, column=3, columnspan=2, sticky=(tk.W))

    durationFrame = makeDurationFrame(frame, valueHolder, componentId)
    durationFrame.grid(row=1, column=3, columnspan=2, sticky=(tk.W))

    # let the user choose between datetime and duration
    endMode = tk.StringVar(value=configuration["general"]["endtype"])
    def toggleEnd():
        if (endMode.get() == "datetime"):
            durationFrame.grid_remove()
            dtEndFrame.grid()
        else:
            durationFrame.grid()
            dtEndFrame.grid_remove()
    toggleEnd()

    dtendButton = ttk.Radiobutton(frame, text="to ", value="datetime", variable=endMode, command=toggleEnd)
    dtendButton.grid(row=0, column=2)
    durationButton = ttk.Radiobutton(frame, text="for ", value="duration", variable=endMode, command=toggleEnd)
    durationButton.grid(row=1, column=2)


    timestate = tk.BooleanVar(value=configuration["general"]["timestate"])
    timestateText = tk.StringVar(value="Remove time")
    def toggleTime():
        actual = not timestate.get()
        if (actual):
            valueHolder["start-addTime"]()
            valueHolder["end-addTime"]() 
            valueHolder["addTime"]()
            timestateText.set("Remove time")
        else:
            valueHolder["start-removeTime"]()
            valueHolder["end-removeTime"]()
            valueHolder["removeTime"]()
            timestateText.set("Include time")
        timestate.set(actual)
    toggleTime()

    timeButton = ttk.Button(frame, textvariable=timestateText, command=toggleTime, takefocus=False)
    timeButton.grid(row=4, column=2)

    return frame

def makeTranspFrame(root: ttk.Frame, valueHolder: dict, componentId: uuid) -> ttk.Frame:
    frame = ttk.Frame(root)

    label = ttk.Label(frame, text="Transparency: ")
    label.grid(row=0, column=0)

    value = tk.StringVar(value=configuration["transparency"]["choices"][0])
    combobox = ttk.Combobox(
        frame,
        values=configuration["transparency"]["choices"],
        state=["readonly"],
    )
    # avoid the selected item to be blue highlighted
    combobox.bind('<<ComboboxSelected>>', lambda e: e.widget.selection_clear())
    combobox.grid(row=0, column=1)

    ToolTip(label, msg="Tells if the event should block overlapping events")

    def getTransp():
        value = combobox.get()
        if (not value or not value.strip()):
            return None
        try:
            tmp = Transparency(value.strip())
            return tmp
        except:
            logging.error(f"Unable to create transp")
            return None
    valueHolder["getTransp"] = getTransp

    return frame

def makeFreeBusyFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    frame = ttk.Frame(root)

    propertiesHolder = {}

    dtStartFrame = makeDtFrame(frame, "start", propertiesHolder, componentId)
    dtStartFrame.grid(row=0, rowspan=2, column=0, sticky=[tk.W, tk.N])

    dtEndFrame = makeDtFrame(frame, "end", propertiesHolder, componentId)
    dtEndFrame.grid(row=0, column=3, sticky=[tk.W])

    durationFrame = makeDurationFrame(frame, propertiesHolder, componentId)
    durationFrame.grid(row=1, column=3)

    # let the user choose between datetime and duration
    endMode = tk.StringVar(value=configuration["general"]["endtype"])
    def toggleEnd():
        if (endMode.get() == "datetime"):
            durationFrame.grid_remove()
            dtEndFrame.grid()
        else:
            durationFrame.grid()
            dtEndFrame.grid_remove()
    toggleEnd()

    dtendButton = ttk.Radiobutton(frame, text="to ", value="datetime", variable=endMode, command=toggleEnd)
    dtendButton.grid(row=0, column=2)
    durationButton = ttk.Radiobutton(frame, text="for ", value="duration", variable=endMode, command=toggleEnd)
    durationButton.grid(row=1, column=2)


    timestate = tk.BooleanVar(value=configuration["general"]["timestate"])
    timestateText = tk.StringVar(value="Remove time")
    def toggleTime():
        actual = not timestate.get()
        if (actual):
            propertiesHolder["start-addTime"]()
            propertiesHolder["end-addTime"]() 
            propertiesHolder["addTime"]()
            timestateText.set("Remove time")
        else:
            propertiesHolder["start-removeTime"]()
            propertiesHolder["end-removeTime"]()
            propertiesHolder["removeTime"]()
            timestateText.set("Include time")
        timestate.set(actual)
    toggleTime()

    timeButton = tk.Button(frame, textvariable=timestateText, command=toggleTime)
    timeButton.grid(row=3, column=0, columnspan=2)

    combobox = ttk.Combobox(
        frame,
        state="readonly",
        values=configuration["fbttype"]["choices"]
    )
    combobox.bind('<<ComboboxSelected>>', lambda e: e.widget.selection_clear())
    combobox.grid(row=3, column=3)

    def getPeriod():
        start = propertiesHolder["start-getDt"]()
        end = None
        if (timestate.get()):
            end = propertiesHolder["end-getDt"]()
        else:
            end = propertiesHolder["getDuration"]()
        
        if (not start or not end):
            return None

        return Period(start, end)

    def getFreeBusy():
        period = getPeriod()
        if (not period):
            return None
        tmp = combobox.get()

        return Freebusytime(period, combobox.get())
    propertyHolder["getFreeBusy"] = getFreeBusy

    return frame