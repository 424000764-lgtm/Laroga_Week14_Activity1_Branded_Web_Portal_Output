from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def services(request):
    context = {
        "services": [
            {"name": "Online Appointments", "text": "Book, reschedule or cancel a clinic visit in a few clicks."},
            {"name": "Patient Records", "text": "Keep visit history and notes organized and easy to find."},
            {"name": "Doctor Schedules", "text": "See which doctors are available and at what times."},
        ]
    }
    return render(request, "services.html", context)


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")
