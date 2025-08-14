from django.shortcuts import render, redirect, get_object_or_404
from .models import ToDo
from .forms import ToDoForm


def home(request):
    posts = ToDo.objects.all().order_by('created_at')
    return render(request, 'todo/home.html', {
        'posts': posts
    })


def create(request):
    if request.method == 'POST':
        form = ToDoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ToDoForm()
        return render(request, 'todo/create.html', {
            'form': form
        })


def delete(request, id):
    post = get_object_or_404(ToDo, id=id)
    post.delete()
    return redirect('home')


def update(request, id):
    post = get_object_or_404(ToDo, id=id)
    if request.method == 'POST':
        form = ToDoForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ToDoForm(instance=post)
        return render(request, 'todo/update.html', {
            'form': form
        })
