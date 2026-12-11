from src.backend.components.component import Component
from src.backend.properties.descriptive import *
from datetime import datetime

class Vtodo(Component):
    def __init__(self,
        dtstamp: datetime,
        dtstart: MyDateTime,
        dtend: MyDateTime,
        classification: Classification = None,
        description: Description = None,
        geo: Geo = None,
        location: Location = None,
        organizer = None,
        percent = None,
        priority: Priority = None,
        recurid = None,
        seq = None,
        status: Status = None,
        rrule = None,
        attach: Attachment = None,
        attendee = None,
        categories: Categories = None,
        comment: Comment = None,
        contact = None,
        exdate = None,
        rstatus = None,
        related = None,
        resources: Resources = None,
        rdate = None
    ):
        self.dtstamp = dtstamp
        self.dtstart = dtstart
        self.end = dtend
        self.classification = classification
        self.description = description
        self.geo = geo
        self.location = location
        self.organizer = organizer
        self.percent = percent
        self.priority = priority
        self.recurid = recurid
        self.seq = seq
        self.status = status
        self.rrule = rrule
        self.attach = attach
        self.attendee = attendee
        self.categories = categories
        self.comment = comment
        self.contact = contact
        self.exdate = exdate
        self.rstatus = rstatus
        self.related = related
        self.resources = resources
        self.rdate = rdate
        self.uid = Uid(hashlib.sha1(text.encode('utf-8')).hexdigest())

    def __str__(self):
        return super().__str__("VTODO")
