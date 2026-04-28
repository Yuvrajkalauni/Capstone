from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Subject
from django.shortcuts import redirect
from .models import StudySession
import json
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


@login_required
def dashboard(request):
    subjects = Subject.objects.filter(user=request.user)

    return render(request, "planner/dashboard.html", {
        "subjects": subjects
    })



@login_required
def add_session(request):
    subjects = Subject.objects.filter(user=request.user)

    if request.method == "POST":
        subject_id = request.POST.get("subject")
        duration = request.POST.get("duration")
        date = request.POST.get("date")

        subject = Subject.objects.get(id=subject_id, user=request.user)

        StudySession.objects.create(
            user=request.user,
            subject=subject,
            duration=duration,
            date=date
        )

        return redirect("dashboard")

    return render(request, "planner/add_session.html", {
        "subjects": subjects
    })




@login_required
def analytics(request):
    sessions = StudySession.objects.filter(user=request.user)

    summary = {}

    for session in sessions:
        subject = session.subject.name
        summary[subject] = summary.get(subject, 0) + session.duration

    labels = list(summary.keys())
    values = list(summary.values())

    return render(request, "planner/analytics.html", {
        "labels": json.dumps(labels),
        "values": json.dumps(values),
        "summary": summary,
    })




def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(request, "planner/signup.html", {"form": form})


@login_required
def add_subject(request):
    if request.method == "POST":
        name = request.POST.get("name")
        Subject.objects.create(
            user=request.user,
            name=name
        )
        return redirect("dashboard")

    return render(request, "planner/add_subject.html")
