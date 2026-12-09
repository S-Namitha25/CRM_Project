
from django.db import models


class Customer(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    company = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        default='Active'
    )


    address = models.CharField(max_length=200, blank=True)

    city = models.CharField(max_length=100, blank=True)

    customer_type = models.CharField(
        max_length=20,
        choices=[
            ('Individual', 'Individual'),
            ('Company', 'Company')
        ],
        blank=True
    )

    date_of_joining = models.DateField(
        null=True,
        blank=True
    )

    notes = models.TextField(blank=True)

    assigned_employee = models.CharField(
        max_length=100,
        blank=True
    )

    lead_source = models.CharField(
        max_length=20,
        choices=[
            ('Website', 'Website'),
            ('Referral', 'Referral'),
            ('Other', 'Other')
        ],
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CalendarEvent(models.Model):

    title = models.CharField(max_length=150)

    customer = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    event_date = models.DateField()

    event_time = models.TimeField(
        null=True,
        blank=True
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Task(models.Model):

    title = models.CharField(max_length=150)

    assigned_employee = models.CharField(max_length=100)

    due_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        default="Pending",
        choices=[
            ("Pending", "Pending"),
            ("In Progress", "In Progress"),
            ("Completed", "Completed")
        ]
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Activity(models.Model):

    action = models.CharField(max_length=200)

    customer = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.action


class Lead(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    company = models.CharField(max_length=100)

    lead_source = models.CharField(
        max_length=20,
        choices=[
            ('Website', 'Website'),
            ('Referral', 'Referral'),
            ('Other', 'Other')
        ],
        default='Website'
    )

    status = models.CharField(
        max_length=20,
        default='New',
        choices=[
            ('New', 'New'),
            ('Contacted', 'Contacted'),
            ('Converted', 'Converted')
        ]
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name