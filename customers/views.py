
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q

from .models import Customer, Lead, CalendarEvent, Task

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(request, "Account created successfully!")
            return redirect("dashboard")

    else:
        form = UserCreationForm()

    return render(request, "customers/signup.html", {
        "form": form
    })


def dashboard(request):

    customers = Customer.objects.all().order_by("-id")

    total_customers = customers.count()
    active_customers = customers.filter(status="Active").count()
    pending_customers = customers.filter(status="Pending").count()

    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "")

    if search:
        customers = customers.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search) |
            Q(company__icontains=search)
        )

    if status:
        customers = customers.filter(status=status)

    calendar_events = CalendarEvent.objects.all().order_by("event_date")[:5]

    tasks = Task.objects.all().order_by("-id")[:5]

    pending_tasks = Task.objects.filter(status="Pending").count()
    completed_tasks = Task.objects.filter(status="Completed").count()

    total_leads = Lead.objects.count()
    total_events = CalendarEvent.objects.count()

    return render(request, "customers/dashboard.html", {
        "customers": customers,
        "total_customers": total_customers,
        "active_customers": active_customers,
        "pending_customers": pending_customers,
        "search": search,
        "selected_status": status,
        "calendar_events": calendar_events,
        "tasks": tasks,
        "pending_tasks": pending_tasks,
        "completed_tasks": completed_tasks,
        "total_leads": total_leads,
        "total_events": total_events,
    })


def add_customer(request):
    if request.method == "POST":

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        company = request.POST.get('company', '').strip()

        status = request.POST.get('status', 'Active')
        customer_type = request.POST.get('customer_type', '')
        address = request.POST.get('address', '').strip()
        city = request.POST.get('city', '').strip()
        date_of_joining = request.POST.get('date_of_joining') or None

        assigned_employee = request.POST.get(
            'assigned_employee', ''
        ).strip()

        lead_source = request.POST.get('lead_source', '')
        notes = request.POST.get('notes', '').strip()

        if not name or not email or not phone or not company:
            return render(request, 'customers/customer_form.html', {
                'error': 'Please fill in all required fields.'
            })

        Customer.objects.create(
            name=name,
            email=email,
            phone=phone,
            company=company,
            status=status,
            customer_type=customer_type,
            address=address,
            city=city,
            date_of_joining=date_of_joining,
            assigned_employee=assigned_employee,
            lead_source=lead_source,
            notes=notes
        )

        messages.success(request, "Customer added successfully!")
        return redirect('dashboard')

    return render(request, 'customers/customer_form.html')


def edit_customer(request, id):

    customer = get_object_or_404(Customer, id=id)

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        company = request.POST.get("company", "").strip()

        if not name or not email or not phone or not company:
            messages.error(request, "Please fill in all required fields.")

        else:
            customer.name = name
            customer.email = email
            customer.phone = phone
            customer.company = company

            customer.status = request.POST.get("status", "Active")
            customer.address = request.POST.get("address", "").strip()
            customer.city = request.POST.get("city", "").strip()
            customer.customer_type = request.POST.get("customer_type", "")
            customer.date_of_joining = request.POST.get("date_of_joining") or None

            customer.notes = request.POST.get("notes", "")

            customer.assigned_employee = request.POST.get(
                "assigned_employee", ""
            ).strip()

            customer.lead_source = request.POST.get("lead_source", "")

            customer.save()

            messages.success(request, "Customer updated successfully!")
            return redirect("dashboard")

    return render(request, "customers/edit_customer.html", {
        "customer": customer
    })


# @login_required
def delete_customer(request, id):

    customer = get_object_or_404(Customer, id=id)

    if request.method == "POST":

        customer.delete()

        messages.success(request, "Customer deleted successfully!")

        return redirect("dashboard")

    return render(request, "customers/confirm_delete.html", {
        "customer": customer
    })



# @login_required
def view_leads(request):

    leads = Lead.objects.all().order_by("-id")

    return render(request, "customers/leads.html", {
        "leads": leads
    })



# @login_required
def add_lead(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        company = request.POST.get("company", "").strip()

        lead_source = request.POST.get("lead_source", "Website")
        status = request.POST.get("status", "New")
        notes = request.POST.get("notes", "").strip()

        if not name or not email or not phone or not company:
            return render(request, "customers/add_lead.html", {
                "error": "Please fill in all required fields."
            })

        Lead.objects.create(
            name=name,
            email=email,
            phone=phone,
            company=company,
            lead_source=lead_source,
            status=status,
            notes=notes
        )

        messages.success(request, "Lead added successfully!")

        return redirect("view_leads")

    return render(request, "customers/add_lead.html")

# @login_required
def edit_lead(request, id):

    lead = get_object_or_404(Lead, id=id)

    if request.method == "POST":

        lead.name = request.POST.get("name", "").strip()
        lead.email = request.POST.get("email", "").strip()
        lead.phone = request.POST.get("phone", "").strip()
        lead.company = request.POST.get("company", "").strip()
        lead.lead_source = request.POST.get("lead_source", "")
        lead.status = request.POST.get("status", "New")
        lead.notes = request.POST.get("notes", "")

        if not lead.name or not lead.email or not lead.phone or not lead.company:
            messages.error(request, "Please fill in all required fields.")

        else:
            lead.save()

            messages.success(request, "Lead updated successfully!")

            return redirect("view_leads")

    return render(request, "customers/edit_lead.html", {
        "lead": lead
    })



# @login_required
def delete_lead(request, id):

    lead = get_object_or_404(Lead, id=id)

    if request.method == "POST":

        lead.delete()

        messages.success(request, "Lead deleted successfully!")

    return redirect("view_leads")


# @login_required
def view_events(request):

    events = CalendarEvent.objects.all().order_by("event_date")

    return render(request, "customers/events.html", {
        "events": events
    })




# @login_required
def add_event(request):

    customers = Customer.objects.all()

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        customer_id = request.POST.get("customer")
        event_date = request.POST.get("event_date")
        event_time = request.POST.get("event_time") or None
        description = request.POST.get("description", "")

        if not title or not event_date:
            return render(request, "customers/add_event.html", {
                "customers": customers,
                "error": "Please enter an event title and date."
            })

        customer = None

        if customer_id:
            customer = get_object_or_404(Customer, id=customer_id)

        CalendarEvent.objects.create(
            title=title,
            customer=customer,
            event_date=event_date,
            event_time=event_time,
            description=description
        )

        messages.success(request, "Event added successfully!")

        return redirect("view_events")

    return render(request, "customers/add_event.html", {
        "customers": customers
    })


# @login_required
def edit_event(request, id):
    event = get_object_or_404(CalendarEvent, id=id)
    customers = Customer.objects.all()

    if request.method == "POST":
        event.title = request.POST.get("title")

        customer_id = request.POST.get("customer")
        event.customer = (
            Customer.objects.filter(id=customer_id).first()
            if customer_id else None
        )

        event.event_date = request.POST.get("event_date")
        event.event_time = request.POST.get("event_time") or None
        event.description = request.POST.get("description")

        event.save()
        messages.success(request, "Event updated successfully!")
        return redirect("view_events")

    return render(request, "customers/edit_event.html", {
        "event": event,
        "customers": customers
    })

# =========================
# DELETE EVENT
# =========================

# @login_required
def delete_event(request, id):

    event = get_object_or_404(CalendarEvent, id=id)

    if request.method == "POST":

        event.delete()

        messages.success(request, "Event deleted successfully!")

    return redirect("view_events")
