from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied

from .forms import (
    TicketForm,
    AssignTicketForm,
    UpdateTicketStatusForm
)

from .models import Ticket
from accounts.decorators import technician_required


# CREATE SUPPORT TICKET
@login_required
def create_ticket(request):

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()

            messages.success(
                request,
                'Your support ticket has been submitted successfully!'
            )

            return redirect('my_tickets')

    else:
        form = TicketForm()

    return render(
        request,
        'tickets/create_ticket.html',
        {'form': form}
    )


# VIEW MY TICKETS
@login_required
def my_tickets(request):

    tickets = Ticket.objects.filter(
        created_by=request.user
    ).order_by('-created_at')

    return render(
        request,
        'tickets/my_tickets.html',
        {'tickets': tickets}
    )


# VIEW TICKET DETAILS
@login_required
def ticket_detail(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        created_by=request.user
    )

    return render(
        request,
        'tickets/ticket_detail.html',
        {'ticket': ticket}
    )


# TECHNICIAN DASHBOARD
@technician_required
def technician_dashboard(request):

    total_tickets = Ticket.objects.count()

    open_tickets = Ticket.objects.filter(
        status='open'
    ).count()

    in_progress_tickets = Ticket.objects.filter(
        status='in_progress'
    ).count()

    resolved_tickets = Ticket.objects.filter(
        status='resolved'
    ).count()

    assigned_tickets = Ticket.objects.filter(
        assigned_to=request.user
    ).count()

    context = {
        'total_tickets': total_tickets,
        'open_tickets': open_tickets,
        'in_progress_tickets': in_progress_tickets,
        'resolved_tickets': resolved_tickets,
        'assigned_tickets': assigned_tickets,
    }

    return render(
        request,
        'tickets/technician_dashboard.html',
        context
    )


# VIEW ALL SUPPORT TICKETS
@technician_required
def all_tickets(request):

    tickets = Ticket.objects.select_related(
        'created_by',
        'assigned_to'
    ).order_by('-created_at')

    return render(
        request,
        'tickets/all_tickets.html',
        {'tickets': tickets}
    )


# ASSIGN TICKET TO TECHNICIAN
@technician_required
def assign_ticket(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    if request.method == 'POST':
        form = AssignTicketForm(
            request.POST,
            instance=ticket
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Ticket successfully assigned to a technician!'
            )

            return redirect('all_tickets')

    else:
        form = AssignTicketForm(instance=ticket)

    return render(
        request,
        'tickets/assign_ticket.html',
        {
            'form': form,
            'ticket': ticket
        }
    )


# VIEW TICKETS ASSIGNED TO ME
@technician_required
def my_assigned_tickets(request):

    tickets = Ticket.objects.filter(
        assigned_to=request.user
    ).select_related(
        'created_by',
        'assigned_to'
    ).order_by('-created_at')

    return render(
        request,
        'tickets/my_assigned_tickets.html',
        {'tickets': tickets}
    )


# UPDATE TICKET STATUS
@technician_required
def update_ticket_status(request, ticket_id):

    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    # Only the assigned technician or a superuser can update the ticket
    if (
        ticket.assigned_to != request.user
        and not request.user.is_superuser
    ):
        raise PermissionDenied

    if request.method == 'POST':

        form = UpdateTicketStatusForm(
            request.POST,
            instance=ticket
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Ticket status updated successfully!'
            )

            return redirect('my_assigned_tickets')

    else:
        form = UpdateTicketStatusForm(
            instance=ticket
        )

    return render(
        request,
        'tickets/update_ticket_status.html',
        {
            'form': form,
            'ticket': ticket
        }
    )
    # TECHNICIAN VIEW TICKET DETAILS
@technician_required
def technician_ticket_detail(request, ticket_id):

    ticket = get_object_or_404(
        Ticket.objects.select_related(
            'created_by',
            'assigned_to'
        ),
        id=ticket_id
    )

    # Only the assigned technician or a superuser can view the ticket
    if (
        ticket.assigned_to != request.user
        and not request.user.is_superuser
    ):
        raise PermissionDenied

    return render(
        request,
        'tickets/technician_ticket_detail.html',
        {'ticket': ticket}
    )