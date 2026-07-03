from django.shortcuts import render


def home(request):
    """
    Display the landing page of Maya Companion AI.
    """
    return render(request, "home.html")