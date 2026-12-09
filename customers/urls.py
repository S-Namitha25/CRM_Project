
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [

    # Dash
    path("", views.dashboard, name="dashboard"),

    # Sign
    path("signup/", views.signup, name="signup"),

    # Login
    path("login/", auth_views.LoginView.as_view(
        template_name="customers/login.html"
    ), name="login"),

    # Logout
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # Customer 
    path("add/", views.add_customer, name="add_customer"),

    path("edit/<int:id>/", views.edit_customer, name="edit_customer"),

    path("delete/<int:id>/", views.delete_customer, name="delete_customer"),

    # Leads 
    path("leads/", views.view_leads, name="view_leads"),

    path("leads/add/", views.add_lead, name="add_lead"),

    path("leads/edit/<int:id>/", views.edit_lead, name="edit_lead"),

    path("leads/delete/<int:id>/", views.delete_lead, name="delete_lead"),

    # Calendar 
    path("events/", views.view_events, name="view_events"),

    path("events/add/", views.add_event, name="add_event"),

    path("events/edit/<int:id>/", views.edit_event, name="edit_event"),

    path("events/delete/<int:id>/", views.delete_event, name="delete_event"),

]
