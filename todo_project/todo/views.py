from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo


def todo_list(request):

    if request.method == "POST":

        # Add task
        if "add_task" in request.POST:
            title = request.POST.get("title")
            description = request.POST.get("description")

            if title:
                Todo.objects.create(
                    title=title,
                    description=description,
                )

            return redirect("todo_list")

        # Edit task
        elif "edit_task" in request.POST:
            task_id = request.POST.get("task_id")
            new_title = request.POST.get("new_title")

            todo = get_object_or_404(Todo, id=task_id)
            todo.title = new_title
            todo.save()

            return redirect("todo_list")

        # Delete task
        elif "delete_task" in request.POST:
            task_id = request.POST.get("task_id")

            todo = get_object_or_404(Todo, id=task_id)
            todo.delete()

            return redirect("todo_list")

        # Clear all
        elif "clear_all" in request.POST:
            Todo.objects.all().delete()
            return redirect("todo_list")

    # GET request
    todos = Todo.objects.all()

    context = {
        "todos": todos,
    }

    return render(request, "todo/list.html", context)