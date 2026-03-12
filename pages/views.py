from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Page, Message
from .forms import PageForm, MessageForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm

# Home
def home(request):
    return render(request, 'home.html')

# About
def about(request):
    return render(request, 'about.html')

# Pages
@login_required
def pages_list(request):
    pages = Page.objects.all()
    return render(request, 'pages/pages_list.html', {'pages': pages})

@login_required
def page_detail(request, pk):
    page = get_object_or_404(Page, pk=pk)
    return render(request, 'pages/page_detail.html', {'page': page})

@login_required
def page_create(request):
    if request.method == 'POST':
        form = PageForm(request.POST)
        if form.is_valid():
            page = form.save(commit=False)
            page.user = request.user
            page.save()
            return redirect('pages_list')
    else:
        form = PageForm()
    return render(request, 'pages/page_form.html', {'form': form})

@login_required
def page_update(request, pk):
    page = get_object_or_404(Page, pk=pk)
    if request.method == 'POST':
        form = PageForm(request.POST, instance=page)
        if form.is_valid():
            form.save()
            return redirect('pages_list')
    else:
        form = PageForm(instance=page)
    return render(request, 'pages/page_form.html', {'form': form})

@login_required
def page_delete(request, pk):
    page = get_object_or_404(Page, pk=pk)
    if request.method == 'POST':
        page.delete()
        return redirect('pages_list')
    return render(request, 'pages/page_confirm_delete.html', {'page': page})

# Messages
@login_required
def messages_list(request):
    messages = Message.objects.filter(receiver=request.user)
    return render(request, 'messages/messages_list.html', {'messages': messages})

@login_required
def send_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.save()
            return redirect('messages_list')
    else:
        form = MessageForm()
    return render(request, 'messages/message_form.html', {'form': form})

# Signup
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})