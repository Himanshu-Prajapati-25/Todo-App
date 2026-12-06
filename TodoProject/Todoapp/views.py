from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Task


def task_list(request):
    user = {
        'name':'Himanshu Prajapati',
        'college':'CCS University Meerut',
        'course':'B.Tech',
        'branch':'Information Technology',
        'email':'hp5122006@gmail.com',
    }
    task = Task.objects.all().order_by('-title')
    return render(request,
                  'Todo/task_list.html',
                  {
                      'task':task,
                      'user':user,
                  }
    )

def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title=title, description=description)
            return redirect(reverse('Todoapp:task_list'))
        error = "Title cannot be empty."
        return render(request, 'Todo/task_form.html', {'error': error})
    return render(request, 'Todo/task_form.html')

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        completed = request.POST.get('completed') == 'on'
        if title:
            task.title = title
            task.description = description
            task.completed = completed
            task.save()
            return redirect('Todoapp:task_list')
        return render(request, 'Todo/task_form.html', {'task':task, 'error':'title cannot be empty'})
    return render(request, 'Todo/task_form.html',{'task':task})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect(reverse('Todoapp:task_list'))
    return render(request, 'Todo/task_confirm_delete.html', {'task':task})

def task_toggle_complete(request, pk):
    task = get_object_or_404(Task, pk = pk)
    if request.method == "POST":
        task.completed = not task.completed
        task.save()
        return redirect('Todoapp:task_list')

def profile(request):

    return render(request, 'Todo/base.html')