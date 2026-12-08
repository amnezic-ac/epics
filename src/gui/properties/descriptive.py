from src.gui.imports import *
from TkToolTip import ToolTip
from src.backend.properties.descriptive import Attachment, Categories, Classification, Comment, Description, Geo, Location, Percent, Priority, Resources, Status, Summary
from src.gui.parameters import *
import re

"""
NOTE: for every function
- frame is the main frame of the property, that's on the caller to grid it
- get<PropertyName>() let the dev call this function later, on component creation. Please ease this call by
    return the object only if everything is fine. Put the object instanciation in try catch scope to be able
    to log the error message if any (still need to be done)
- please put [Component {componentId}] at the beginning of every logs for simpler debugging
"""

# TODO: remake makePercentFrame
# TODO: use parameter frame functions in property frame functions
# TODO: put every property object creation in a try catch scope
# TODO: check that everything is logged well

def makeAttachmentFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame :
    """
    create a frame for attachment property and a lambda function to get the attachment object

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the attachment object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created attachment frame (still needs to be grided)
    """
    frame = ttk.Frame(root)
    # only entry widget needs to be resized on window resize
    frame.columnconfigure(1, weight=1)

    entry = tk.Entry(frame)
    entry.grid(row=0, column=1)
    entry.grid_remove()

    tooltipLabel =  ttk.Label(frame, text=" ? ")
    tooltipLabel.grid(row=0, column=2)
    ToolTip(tooltipLabel, msg="Please enter a link to access the document", follow=True)

    state = tk.BooleanVar(value=False)
    def toggleParameterFrame():
        if (state.get()):
            button.config(text="Attachment : ")
            entry.grid()
        else:
            entry.grid_remove()
            button.config(text="Attachment ?")

    button = tk.Checkbutton(frame, text="Attachment ?", variable=state, offvalue=False, onvalue=True, command=toggleParameterFrame)
    button.grid(row=0, column=0)

    propertyHolder["state"] = state
    def getAttachment():
        try:
            tmp = None
            if (entry.get()):
                tmp = Attachment(entry.get(), None, None, None)
            return tmp
        except:
            logging.warn(f"[Component {id_}] Failed to create attachement")
            return None
    propertyHolder["getAttachment"] = getAttachment

    return frame

def makeCategoriesFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame :
    """
    create a frame for categories property and a lambda function to get the Categories object

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Categories object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created categories frame (still needs to be grided)
    """

    frame = ttk.Frame(root)

    listbox = tk.Listbox(
        frame,
        selectmode="multiple",
        exportselection=False, # NOTE: don't remove: avoid listbox selection being vanished when focus on another widget
        height=min(configuration["categories"]["height"], len(configuration["categories"]["choices"]))
    )
    for i in range(len(configuration["categories"]["choices"])):
        listbox.insert(i, configuration["categories"]["choices"][i])
    listbox.grid(row=0, rowspan=3, column=0, sticky=[tk.N])

    def getCategories():
        selectedCategories = [listbox.get(index) for index in listbox.curselection()]
        if (selectedCategories == []):
            return None
        try:
            categories = Categories(selectedCategories)
            return categories
        except:
            logging.warn(f"[Component {componentId}] Unable to create categories")
            return None
    propertyHolder["getCategories"] = getCategories

    return frame

def makeClassificationFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for classification property and a lambda function to get the Classification object

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Classification object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created classification frame (still needs to be grided)
    """

    # main frame
    frame = ttk.Frame(root)

    # display all the categories
    placeholder = "Choose a classification"
    choice = tk.StringVar(value=placeholder)
    combobox = ttk.Combobox(
        frame,
        textvariable=choice,
        values=configuration["classification"]["choices"],
        state=["readonly"],
        height=min(configuration["classification"]["height"], len(configuration["classification"]["choices"])),
    )
    combobox.set(placeholder)
    # avoid selected item to be blue highlighted
    combobox.bind('<<ComboboxSelected>>', lambda e: e.widget.selection_clear())
    frame.columnconfigure(0, weight=1)
    combobox.grid(row=0, column=0, columnspan=2, sticky="nsew")

    def getClassification():
        try:
            value = combobox.get()
            if (not value):
                return None
            if (not value.strip() or value == placeholder):
                return None
            return Classification(value.strip())
        except:
            logging.debug(f"[Component {componentId}] Unable to create the classification object")
    propertyHolder["getClassification"] = getClassification

    entryValue = tk.StringVar(value="")
    entry = ttk.Entry(frame, textvariable=entryValue)
    entry.grid(row=1, column=0, sticky="nsew")

    # let the user add a new classification for this particular component
    def add():
        value = entryValue.get()
        if (value and value not in combobox["values"] and value != placeholder):
            newChoices = list(combobox["values"])
            newChoices.append(value)
            combobox["values"] = newChoices
            # the listbox height resize dynamically
            combobox.config(height=min(configuration["classification"]["height"], len(combobox["values"])))
            choice.set(value=value)
            entryValue.set("") 
    addButton = tk.Button(frame, text="+", command=add)
    addButton.grid(row=1, column=1, sticky="nsew")

    return frame

# TODO: check if it works
# TODO: add logging
def makeCommentFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for comment property and a lambda function to get the Comment object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Comment object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created comment frame (still needs to be grided)
    """

    frame = ttk.Frame(root)
    frame.columnconfigure(1, weight=1)

    label = ttk.Label(frame, text="Comment: ")
    label.grid(row=0, column=0)

    textWidget = tk.Text(frame)
    textWidget.grid(row=0, column=1)

    # hold the information if parameters frame exist and are displayed
    state = tk.BooleanVar(value=False)
    languageDict = {}
    languageFrame = None
    altrepDict = {}
    altrepFrame = None

    def toggleParameterFrame(event):
        # nonlocal let the two frames be created only if needed
        nonlocal languageFrame
        nonlocal altrepFrame
        # reverse the boolean value if label is clicked
        actual = not state.get()
        if (actual):
            if (not languageFrame):
                altrepFrame = makeAlternativeRepresentationFrame(frame, altrepDict, "comment")
                altrepFrame.grid(row=1, column=1, sticky="nsew")
                languageFrame = makeLanguageFrame(frame, languageDict)
                languageFrame.grid(row=2, column=1, sticky="nsew")
            altrepFrame.grid()
            languageFrame.grid()
        else:
            altrepFrame.grid_remove()
            languageFrame.grid_remove()
        state.set(actual)
    label.bind('<Double-1>', toggleParameterFrame)
 

    def getComment():
        try:
            value = textWidget.get('1.0', 'end')
            if (not value or not value.strip()):
                return None
            value = value.strip()
            altrep = altrepDict["getValue"]() if state.get() else None
            language = languageDict["getValue"]() if state.get() else None
            return Summary(value, altrep, language)
        except:
            logging.debug(f"[Component {componentId}] Unable to create comment object")
            return None
    propertyHolder["getComment"] = getComment

    return frame

# FIXME: when resized, the second column could disappear below the first one
def makeDescriptionFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for description property and a lambda function to get the Description object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Description object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created description frame (still needs to be grided)
    """

    frame = ttk.LabelFrame(root, text="Description")

    textWidget = tk.Text(
        frame,
        height=configuration["description"]["height"],
        width=configuration["description"]["width"]
    )
    textWidget.grid(row=0, column=0, columnspan=2)

    # hold the information if parameters frame exist and are displayed
    state = tk.BooleanVar(value=False)
    languageDict = {}
    languageFrame = None
    altrepDict = {}
    altrepFrame = None

    def toggleParameterFrame(event):
        # nonlocal let the two frames be created only if needed
        nonlocal languageFrame
        nonlocal altrepFrame
        # reverse the boolean value if label is clicked
        actual = not state.get()
        if (actual):
            if (not languageFrame):
                altrepFrame = makeAlternativeRepresentationFrame(frame, altrepDict, "title")
                altrepFrame.grid(row=1, column=1, sticky="nsew")
                languageFrame = makeLanguageFrame(frame, languageDict)
                languageFrame.grid(row=2, column=1, sticky="nsew")
            altrepFrame.grid()
            languageFrame.grid()
        else:
            altrepFrame.grid_remove()
            languageFrame.grid_remove()
        state.set(actual)
    textWidget.bind('<Double-1>', toggleParameterFrame)

    def getDescription():
        try:
            text = textWidget.get('1.0', 'end')
            if (not text or not text.strip()):
                return None

            text = text.strip()
            language = None if not state.get() else languageDict["getValue"]()
            altrep = None if not state.get() else altrepDict["getValue"]()
            return Description(text, altrep, language)
        except:
            logging.debug(f"[Component {componentId}] Unable to create description object")
            return None
    propertyHolder["getDescription"] = getDescription

    return frame

def makeGeoFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for geo property and a lambda function to get the Geo object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Geo object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created geo frame (still needs to be grided)
    """

    frame = ttk.Frame(root)

    def checkLat(value):
        return bool(re.match(r"(^(\+|-)?(([0-9]|[1-8][0-9]|(90))(\.[0-9]{,6})?|)?)$", value))
    def checkLong(value):
        return bool(re.match(r"^((\+|-)?(([0-9]|[1-9][0-9]|1[0-7][0-9]|180)(\.[0-9]{,6})?|)?)$", value))

    latSpinbox = ttk.Spinbox(
        frame,
        from_=-90.000000,
        to=90.000000,
        wrap=True,
        increment=0.000001,
        validate="key",
        validatecommand=(frame.register(checkLat), '%P')
    )
    latSpinbox.grid(row=1, column=1)

    sep = ttk.Label(frame, text=" ; ")
    sep.grid(row=1, column=2)

    longSpinbox = ttk.Spinbox(
        frame,
        from_=-180.000000,
        to=180.000000,
        wrap=True,
        increment=0.000001,
        validate="key",
        validatecommand=(frame.register(checkLong), '%P')
    )
    longSpinbox.grid(row=1, column=3)

    
    def getGeo():
        try:
            latText = latSpinbox.get()
            if (latText == "" or not checkLat(latText)):
                return None
            longText = longSpinbox.get()
            if (longText == "" or not checkLong(longText)):
                return None
            lat = float(latText)
            long = float(longText)
            tmp = Geo(lat, long)
            return tmp
        except:
            logging.error(f"[Component {componentId}] Unable to make geo object")
            return None
    propertyHolder["getGeo"] = getGeo

    return frame

def makeLocationFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for location property and a lambda function to get the Location object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Location object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created location frame (still needs to be grided)
    """

    frame = ttk.Frame(root)
    frame.columnconfigure(1, weight=1)

    label = ttk.Label(frame, text="Location: ")
    label.grid(row=0, column=0)

    entry = tk.Entry(frame)
    entry.grid(row=0, column=1, stick="nsew")

    # hold the information if parameters frame exist and are displayed
    state = tk.BooleanVar(value=False)
    languageDict = {}
    languageFrame = None
    altrepDict = {}
    altrepFrame = None

    def toggleParameterFrame(event):
        # nonlocal let the two frames be created only if needed
        nonlocal languageFrame
        nonlocal altrepFrame
        # reverse the boolean value if label is clicked
        actual = not state.get()
        if (actual):
            if (not languageFrame):
                altrepFrame = makeAlternativeRepresentationFrame(frame, altrepDict, "location")
                altrepFrame.grid(row=1, column=1, sticky="nsew")
                languageFrame = makeLanguageFrame(frame, languageDict)
                languageFrame.grid(row=2, column=1, sticky="nsew")
            altrepFrame.grid()
            languageFrame.grid()
        else:
            altrepFrame.grid_remove()
            languageFrame.grid_remove()
        state.set(actual)
    label.bind('<Double-1>', toggleParameterFrame)

    def getLocation():
        try:
            if (not entry.get()):
                return None
            if (not entry.get().strip()):
                return None
            value = entry.get().strip()
            altrep = altrepDict["getValue"]() if state.get() else None
            language = languageDict["getValue"]() if state.get() else None
            return Location(value, altrep, language)
        except:
            logging.debug(f"[Component {componentId}] Unable to create location object")
    propertyHolder["getLocation"] = getLocation

    return frame

def makePercentFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame :
    """
    create a frame for percent property and a lambda function to get the Percent object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Percent object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created percent frame (still needs to be grided)
    """

    frame = ttk.Frame(root)

    label = ttk.Label(frame, text="Completed at ")
    label.grid(row=0, column=0)

    def checkPercent(value):
        if (value == ""):
            return True
        try:
            result = int(value)
            return result >= 0 and result <= 100
        except:
            return False

    spinbox = ttk.Spinbox(
        frame,
        from_=0,
        to=100,
        wrap=True,
        validate="key",
        width=3,
        validatecommand=(frame.register(checkPercent), '%P')
    )
    spinbox.grid(row=0, column=1)

    def getPercent():
        value = spinbox.get()
        if (not value):
            return None
        return Percent(int(value))
    propertyHolder["getPercent"] = getPercent

    return frame

def makePriorityFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for priority property and a lambda function to get the Priority object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Priority object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created priority frame (still needs to be grided)
    """

    frame = ttk.Frame(root)

    ttk.Label(frame, text="Priority level: ").grid(row=0, column=0)
    priority = tk.StringVar(value="")
    spinbox = ttk.Spinbox(
        frame,
        from_=configuration["priority"]["min"],
        to=configuration["priority"]["max"],
        increment=configuration["priority"]["step"],
        textvariable=priority,
        wrap=True
    )
    spinbox.set(configuration["priority"]["default"])
    spinbox.grid(row=0, column=1)

    def getPriority():
        if (not priority.get()):
            return None
        try:
            tmp = Priority(int(priority.get()))
            # logging.debug(f"priority successfully created")
            return tmp
        except:
            logging.error(f"[Component {componentId}] Unable to create priority")
            return None
    propertyHolder["getPriority"] = getPriority

    return frame

def makeResourceFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for resources property and a lambda function to get the Resources object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Resources object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created resources frame (still needs to be grided)
    """

    frame = ttk.Frame(root)
    label = ttk.Label(frame, text="Required resources")
    label.grid(row=0, column=0, columnspan=2)
    frame.columnconfigure(0, weight=1)

    listbox = tk.Listbox(
        frame,
        selectmode="multiple",
        exportselection=False,
        height=min(configuration["resources"]["height"], len(configuration["resources"]["choices"])),
        width=max([len(item) for item in configuration["resources"]["choices"]])
    )
    for i in range(len(configuration["resources"]["choices"])):
        listbox.insert(i, configuration["resources"]["choices"][i])
    listbox.grid(row=1, column=0, rowspan=2, sticky=(tk.N, tk.S))

    scrollbar = ttk.Scrollbar(
        frame,
        orient=tk.VERTICAL,
        command=listbox.yview  # Link scrollbar to listbox
    )
    scrollbar.grid(row=1, column=1, rowspan=2, sticky=(tk.N, tk.S))
    listbox["yscrollcommand"] = scrollbar.set

    # hold the information if parameters frame exist and are displayed
    state = tk.BooleanVar(value=False)
    languageDict = {}
    languageFrame = None
    altrepDict = {}
    altrepFrame = None

    def toggleParameterFrame(event):
        # nonlocal let the two frames be created only if needed
        nonlocal languageFrame
        nonlocal altrepFrame
        # reverse the boolean value if label is clicked
        actual = not state.get()
        if (actual):
            if (not languageFrame):
                altrepFrame = makeAlternativeRepresentationFrame(frame, altrepDict, "title")
                altrepFrame.grid(row=1, column=2, sticky="nsew")
                languageFrame = makeLanguageFrame(frame, languageDict)
                languageFrame.grid(row=2, column=2, sticky="nsew")
            altrepFrame.grid()
            languageFrame.grid()
        else:
            altrepFrame.grid_remove()
            languageFrame.grid_remove()
        state.set(actual)
    label.bind('<Double-1>', toggleParameterFrame)


    def getResources():
        tmpList = [listbox.get(index) for index in listbox.curselection()]
        if (tmpList == []):
            return None
        try:
            altrep = altrepDict["getValue"]() if state.get() else None
            language = languageDict["getValue"]() if state.get() else None
            resources = Resources(tmpList, altrep, language)
            return resources
        except:
            raise Exception(f"[Component {componentId}] Unable to make the resources property")
    propertyHolder["getResources"] = getResources

    return frame

def makeStatusFrame(root: ttk.Frame, propertyHolder: dict, componentType: str, componentId: uuid) -> ttk.Frame:
    """
    create a frame for status property and a lambda function to get the Status object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Status object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created status frame (still needs to be grided)
    """
    if (componentType not in ["event", "journal", "todo"]):
        logging.error(f"[Component {componentId}] {componentType} is not a valid component, please choose between event, todo and journal.")
        raise Exception(f"[Component {componentId}] {componentType} is not a valid component, please choose between event, todo and journal.")

    frame = ttk.Frame(root)

    label = ttk.Label(frame, text="Status: ")
    label.grid(row=0, column=0)

    combobox = ttk.Combobox(
        frame,
        values=configuration["status"][f"{componentType}"],
        state=["readonly"]
    )
    # avoid the selected item to be blue highlighted
    combobox.bind('<<ComboboxSelected>>', lambda e: e.widget.selection_clear())
    combobox.grid(row=0, column=1)

    def getStatus():
        try:
            value = combobox.get()
            if (not value or not value.strip()):
                return None
            status = Status(value.strip())
            print(status)
            return status
        except:
            logging.debug(f"[Component {componentId}] Unable to create status object")
            return None
    propertyHolder["getStatus"] = getStatus

    return frame

def makeSummaryFrame(root: ttk.Frame, propertyHolder: dict, componentId: uuid) -> ttk.Frame:
    """
    create a frame for summary property and a lambda function to get the Summary object with propertyHolder["getValue"]()

    Params:
    ------
    - root: ttk.Frame
        frame in which the newly created frame will be contained
    - propertyHolder: dict
        dictionnary that will hold a lambda function which returns the Summary object from the user input, None if any error occured
    - componentId: uuid
        ID of the parent component

    Returns:
    -------
    - ttk.Frame: the newly created summary frame (still needs to be grided)
    """

    frame = ttk.Frame(root)
    frame.columnconfigure(1, weight=1)

    label =  ttk.Label(frame, text="Title: ")
    label.grid(row=0, column=0)

    entry = ttk.Entry(frame)
    entry.grid(row=0, column=1, sticky="nsew")

    # hold the information if parameters frame exist and are displayed
    state = tk.BooleanVar(value=False)
    languageDict = {}
    languageFrame = None
    altrepDict = {}
    altrepFrame = None

    def toggleParameterFrame(event):
        # nonlocal let the two frames be created only if needed
        nonlocal languageFrame
        nonlocal altrepFrame
        # reverse the boolean value if label is clicked
        actual = not state.get()
        if (actual):
            if (not languageFrame):
                altrepFrame = makeAlternativeRepresentationFrame(frame, altrepDict, "title")
                altrepFrame.grid(row=1, column=1, sticky="nsew")
                languageFrame = makeLanguageFrame(frame, languageDict)
                languageFrame.grid(row=2, column=1, sticky="nsew")
            altrepFrame.grid()
            languageFrame.grid()
        else:
            altrepFrame.grid_remove()
            languageFrame.grid_remove()
        state.set(actual)
    label.bind('<Double-1>', toggleParameterFrame)

    def getSummary():
        try:
            if (not entry.get()):
                return None
            if (not entry.get().strip()):
                return None
            value = entry.get().strip()
            altrep = altrepDict["getValue"]() if state.get() else None
            language = languageDict["getValue"]() if state.get() else None
            return Summary(value, altrep, language)
        except:
            logging.debug(f"[Component {componentId}] Unable to create summary object")
            return None
    propertyHolder["getSummary"] = getSummary
    # to be able to display the title in real time
    propertyHolder["titleEntry"] = entry

    return frame
