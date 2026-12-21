from django.shortcuts import render, redirect
from .models import Student, StudentHistory


def home(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            rollno=request.POST.get("rollno"),
            branch=request.POST.get("branch"),
            gender=request.POST.get("gender"),
            adress=request.POST.get("adress")
        )
        return redirect("display")

    return render(request, "home.html")


def display(request):
    students = Student.objects.all()
    return render(request, "display.html", {"students": students})


def update(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.rollno = request.POST.get("rollno")
        student.branch = request.POST.get("branch")
        student.gender = request.POST.get("gender")
        student.adress = request.POST.get("adress")
        student.save()

        return redirect("display")

    return render(request, "update.html", {"student": student})


def delete(request, id):
    student = Student.objects.get(id=id)

    StudentHistory.objects.create(
        name=student.name,
        age=student.age,
        rollno=student.rollno,
        branch=student.branch,
        gender=student.gender,
        adress=student.adress
    )

    student.delete()

    return redirect("history")


def history(request):
    students = StudentHistory.objects.all()
    return render(request, "history.html", {"students": students})