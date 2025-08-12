from django.shortcuts import render
from .models import Room



def createRoom(request):
    if request.method == "POST":
        room = Room.objects.get_or_create()
        return render(request, 'joinroom.html')
    
    elif request.method == "GET":
        return render(request, 'createroom.html')

def roomControls(request):
    if request.method == "POST":
        pass
    elif request.method == "GET":
        pass 