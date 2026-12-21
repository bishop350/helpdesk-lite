from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def technician_required(view_func):

    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        is_technician = request.user.groups.filter(
            name='Technicians'
        ).exists()

        # Allow technicians and Django superusers
        if not is_technician and not request.user.is_superuser:
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper