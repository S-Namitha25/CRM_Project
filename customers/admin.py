from django.contrib import admin
from .models import Customer, Lead, CalendarEvent, Task, Activity

admin.site.register(Customer)
admin.site.register(Lead)
admin.site.register(CalendarEvent)
admin.site.register(Task)
admin.site.register(Activity)