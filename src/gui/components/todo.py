from src.gui.imports import *
from datetime import datetime, timedelta
from src.backend.components.vtodo import Vtodo
import uuid

from src.gui.properties.descriptive import *
from src.gui.properties.datetime import *
from src.gui.properties.recurrence import makeRruleFrame
from src.gui.properties.relationship import makeAttendeeFrame, makeOrganizerFrame, makeURLFrame
from src.backend.datatypes import MyDateTime


def makeTodoFrame(root: ttk.Frame, eventHolder: dict, calId: uuid) -> ttk.Frame:
    id_ = uuid.uuid4()
    logging.debug(f"[Todo {id_}] User opened a new event frame from {calId} calendar")
    frame = ttk.Frame(root)
    for i in range(5):
        frame.columnconfigure(i, weight=1, uniform="cols")
    propertiesHolder = {}

    # title and classification
    titleFrame = makeSummaryFrame(frame, propertiesHolder, id_)
    # to be able to display the title in real time
    eventHolder["titleEntry"] = propertiesHolder["titleEntry"]
    titleFrame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.N))

    priorityFrame = makePriorityFrame(frame, propertiesHolder, id_)
    priorityFrame.grid(row=0, column=4, sticky=(tk.E))


    # start, end and duration
    dtStartFrame = makeDtFrame(frame, "start", propertiesHolder, id_)
    dtStartFrame.grid(row=1, rowspan=2, column=0, columnspan=2, sticky=[tk.W, tk.N])

    dtEndFrame = makeDtFrame(frame, "end", propertiesHolder, id_)
    dtEndFrame.grid(row=1, column=3, columnspan=2, sticky=(tk.E))

    durationFrame = makeDurationFrame(frame, propertiesHolder, id_)
    durationFrame.grid(row=2, column=3, columnspan=2, sticky=(tk.E))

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
    dtendButton.grid(row=1, column=2)
    durationButton = ttk.Radiobutton(frame, text="for ", value="duration", variable=endMode, command=toggleEnd)
    durationButton.grid(row=2, column=2)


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

    timeButton = ttk.Button(frame, textvariable=timestateText, command=toggleTime, takefocus=False)
    timeButton.grid(row=4, column=2)
    
    descriptionFrame = makeDescriptionFrame(frame, propertiesHolder, id_)
    descriptionFrame.grid(row=5, column=0, columnspan=4, sticky=(tk.W))

    # need to add percent frame
    
    categoriesFrame = makeCategoriesFrame(frame, propertiesHolder, id_)
    categoriesFrame.grid(row=6, column=0, columnspan=2, sticky=(tk.W))

    classificationFrame = makeClassificationFrame(frame, propertiesHolder, id_)
    classificationFrame.grid(row=6, column=3, columnspan=2, sticky=(tk.E))


    # location and priority
    # locationFrame = makeLocationFrame(frame, propertiesHolder, id_)
    # locationFrame.grid(row=8, column=4, columnspan=2, sticky=(tk.E))


    # categories

    # organizer and attendees
    # attachment
    attachmentFrame = makeAttachmentFrame(frame, propertiesHolder, id_)
    # attachmentFrame.grid(row=7, column=0, columnspan=2, sticky=[tk.W])

    # description

    # optional
    # hiddableFrame = ttk.Frame(frame)
    # for i in range (5):
    #     hiddableFrame.columnconfigure(i, weight=1, uniform="cols")
    optionState = tk.BooleanVar(value=configuration["general"]["event"]["open-opt"])
    # def toggleHiddableFrame():
    #     actual = not optionState.get()
    #     if (actual):
    #         hiddableFrame.grid()
    #     else:
    #         hiddableFrame.grid_remove()
    #     optionState.set(actual)
    # frame.grid(row=9, column=0, columnspan=5, sticky=(tk.N, tk.S, tk.E, tk.W))

    # rrule

    # transp and geo
    # transpFrame = makeTranspFrame(hiddableFrame, propertiesHolder, id_)
    # transpFrame.grid(row=0, column=0, columnspan=4, sticky=(tk.W))

    # geoFrame = makeGeoFrame(hiddableFrame, propertiesHolder, id_)
    # geoFrame.grid(row=0, column=4, columnspan=2, sticky=(tk.E))

    # status
    # statusFrame = makeStatusFrame(hiddableFrame, propertiesHolder, "event", id_)
    # statusFrame.grid(row=1, column=0, columnspan=5, sticky=(tk.W))
    # url
    # comment
    # commentFrame = makeCommentFrame(hiddableFrame, propertiesHolder, id_)
    # commentFrame.grid(row=4, column=0, columnspan=5, sticky=(tk.W))

    # resources
    # resourcesFrame = makeResourceFrame(frame, propertiesHolder, id_)
    # resourcesFrame.grid(row=15, column=0)
    # hiddableFrame.grid(row=10, column=0, columnspan=5, sticky="nsew")

    toggleFrameButton = ttk.Button(
        frame,
        text="Show more details" if not optionState.get() else "Show less details",
        # command=toggleHiddableFrame,
        takefocus=False
    )
    toggleFrameButton.grid(row=16, column=2)

    cancelButton = ttk.Button(frame, text="Cancel", style="Irreversible.TButton", takefocus=False)
    cancelButton.grid(row=16, column=0)
    def createTodo():
        logging.debug(f"[Todo {id_}] User clicked on confirm or modify button")
        now = datetime.now()
        try:
            end = None
            if (endMode.get() == "datetime"):
                end = propertiesHolder["end-getDt"]()
            else:
                end = propertiesHolder["getDuration"]()

            # options = optionState.get()

            todo = Vtodo(
                datetime.now(),
                dtstart=propertiesHolder["start-getDt"](),
                dtend=end,
                classification=propertiesHolder["getClassification"](),
                description=propertiesHolder["getDescription"](),
                geo=None, # propertiesHolder["getGeo"](),
                location=None, # propertiesHolder["getLocation"](),
                organizer=None,
                percent=None,
                priority=propertiesHolder["getPriority"](),
                recurid=None,
                seq=None,
                status=None, # propertiesHolder["getStatus"](),
                rrule=None,
                attach=None,
                attendee=None,
                categories=propertiesHolder["getCategories"](),
                comment=None, # propertiesHolder["getComment"](),
                contact=None,
                exdate=None,
                rstatus=None,
                related=None,
                resources=None,
                rdate=None
            )
            logging.debug(f"[Todo {id_}] User successfully created {propertiesHolder["titleEntry"].get()} task")
            print("-"*25)
            print(todo)
            print("-"*25)
            return todo
        except:
            logging.error(f"[Todo {id_}] Unable to create {id_} task")
            return None
    eventHolder["getValue"] = createTodo
    confirmButton = ttk.Button(frame, text="Check the event", takefocus=False)
    confirmButton.grid(row=16, column=4)

    return frame