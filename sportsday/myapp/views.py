import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST
from .models import Registration


@ensure_csrf_cookie
def index(request):
    """Render the Sports Day Event Registration Figma web prototype."""
    return render(request, 'myapp/index.html')


@require_POST
def register_event(request):
    """Validate and save a Sports Day event registration submission."""
    try:
        data = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'ok': False, 'error': 'Invalid JSON payload.'}, status=400)

    name = str(data.get('name', '')).strip()
    reg_no = str(data.get('reg_no', '')).strip()
    mobile_no = str(data.get('mobile_no', '')).strip()
    dept = str(data.get('dept', '')).strip()
    event = str(data.get('event', 'CRICKET')).strip().upper() or 'CRICKET'

    try:
        age = int(data.get('age', 0))
    except (TypeError, ValueError):
        age = 0

    if not all([name, reg_no, mobile_no, dept]) or age < 15 or age > 60:
        return JsonResponse(
            {'ok': False, 'error': 'Please fill all fields with valid details (Age 15-60).'},
            status=400,
        )

    valid_events = {choice[0] for choice in Registration.EVENT_CHOICES}
    if event not in valid_events:
        event = 'CRICKET'

    entry = Registration.objects.create(
        name=name,
        reg_no=reg_no,
        mobile_no=mobile_no,
        age=age,
        dept=dept,
        event=event,
    )

    return JsonResponse(
        {
            'ok': True,
            'registration': {
                'id': entry.id,
                'name': entry.name,
                'reg_no': entry.reg_no,
                'mobile_no': entry.mobile_no,
                'age': entry.age,
                'dept': entry.dept,
                'event': entry.event,
            },
        },
        status=201,
    )


@require_GET
def list_registrations(request):
    """Return recent Sports Day registrations for the dashboard drawer."""
    entries = list(
        Registration.objects.values('id', 'name', 'reg_no', 'mobile_no', 'age', 'dept', 'event')[:25]
    )
    return JsonResponse({'ok': True, 'registrations': entries})
