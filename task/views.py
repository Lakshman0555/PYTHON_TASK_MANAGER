from django.shortcuts import redirect, render
from .models import Task
# Create your views here.
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'task/task_list.html', {'tasks':tasks})

def add_task(request):
    if request.method == 'POST':
        title=request.POST.get('title')
        description = request.POST.get('description')
        Task.objects.create(title=title,description=description)

    return redirect(task_list)