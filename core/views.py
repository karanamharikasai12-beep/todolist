from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskForm
from tasks.models import Task


def todo_list(request):
    return render_task_list(request, TaskForm())


def render_task_list(request, task_form):
    tasks = Task.objects.order_by("-pk")
    completed_count = sum(task.completed for task in tasks)
    total_count = len(tasks)
    return render(
        request,
        "core/todo_list.html",
        {
            "tasks": tasks,
            "task_form": task_form,
            "total_count": total_count,
            "completed_count": completed_count,
            "remaining_count": total_count - completed_count,
        },
    )


@require_POST
def create_task(request):
    task_form = TaskForm(request.POST)
    if task_form.is_valid():
        task_form.save()
        return redirect("todo_list")
    return render_task_list(request, task_form)


@require_http_methods(["GET", "POST"])
def update_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task_form = TaskForm(
        request.POST if request.method == "POST" else None,
        instance=task,
    )
    if request.method == "POST" and task_form.is_valid():
        task_form.save()
        return redirect("todo_list")
    return render(
        request,
        "core/task_form.html",
        {"task_form": task_form, "task": task},
        status=400 if request.method == "POST" else 200,
    )


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.delete()
    return redirect("todo_list")


@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("todo_list")
