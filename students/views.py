from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from .models import ExamSubmission
from .forms import ExamSubmissionForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'students/login.html', {'error': 'Invalid credentials'})
    return render(request, 'students/login.html')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'students/dashboard.html', {'user': request.user})

@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def exam_form(request):
    if request.method == 'POST':
        form = ExamSubmissionForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'students/success.html')
    else:
        form = ExamSubmissionForm()
    return render(request, 'students/exam_form.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

