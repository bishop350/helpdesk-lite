from django.urls import path
from . import views

urlpatterns = [

    # CUSTOMER URLS
    path('create/', views.create_ticket, name='create_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('ticket/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),

    # TECHNICIAN DASHBOARD
    path(
        'technician-dashboard/',
        views.technician_dashboard,
        name='technician_dashboard'
    ),

    # VIEW ALL TICKETS
    path('all-tickets/', views.all_tickets, name='all_tickets'),

    # ASSIGN TICKET
    path(
        'assign-ticket/<int:ticket_id>/',
        views.assign_ticket,
        name='assign_ticket'
    ),

    # MY ASSIGNED TICKETS
    path(
        'my-assigned-tickets/',
        views.my_assigned_tickets,
        name='my_assigned_tickets'
    ),

    # UPDATE TICKET STATUS
    path(
        'update-status/<int:ticket_id>/',
        views.update_ticket_status,
        name='update_ticket_status'
    ),

    # TECHNICIAN TICKET DETAILS
    path(
        'technician-ticket/<int:ticket_id>/',
        views.technician_ticket_detail,
        name='technician_ticket_detail'
    ),
]