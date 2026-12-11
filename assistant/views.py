from django.http import HttpResponse


def home(request):
    return HttpResponse("The starter project is running.")
