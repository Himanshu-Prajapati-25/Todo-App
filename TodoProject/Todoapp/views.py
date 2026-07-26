from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpResponse
from .models import Task

def task_list(request):
    task = Task.objects.all().order_by('-title')
    return render(request, 'Todo/task_list.html', {'tasks':task})

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title=title, description=description)
            return redirect(reverse('Todo:task_list'))
        return render

        