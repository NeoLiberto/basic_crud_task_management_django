from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import *

# Create your views here.


def index(request):
    return render(request, 'task/base.html')


def addTask(request):
    if request.method == "POST":
        name = request.POST.get("name")
        date = request.POST.get("date")
        task = Task(
            name=name,
            date=date
            
        )
        task.save()
        return redirect('task_list')
    
    return render(request, 'task/add_task.html')

def TaskList(request):
    task_list = Task.objects.all()

    return render(request, 'task/task_list.html', context={'task_list':task_list, 'message':'Aucun'})



def TaskUpdate(request, id):
    task = get_object_or_404(Task, pk=id)
    if request.method == "POST":
        task.name = request.POST.get("name")
        task.date = request.POST.get("date")
        
        task.save()
        return redirect('task_list')
    return render(request, 'task/task_update.html', context={'task':task})


def TaskDelete(request, id):
    task = get_object_or_404(Task, pk=id)
    
    if request.method == "POST":
        task.delete()
        return redirect('task_list')
    
    return render(request, 'task/task_delete.html', context={'task':task})