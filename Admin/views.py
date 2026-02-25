from django.shortcuts import render, redirect, get_object_or_404

from Admin.models import Student

# Create your views here.
def index(request):
    students = Student.objects.all()
    return render(request, 'index.html',{'students':students})
def add_record(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        email = request.POST.get('email')

        Student.objects.create(
            name=name,
            course=course,
            age=age,
            email=email)
        return redirect('index')
    return render(request, 'add_record.html')

def update_record(request,id):
    students = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        students.name = request.POST.get('name')
        students.course = request.POST.get('course')
        students.age = request.POST.get('age')
        students.email = request.POST.get('email')
        students.date = request.POST.get('date')
        students.save()
        return redirect('index')

    return render(request, 'update_record.html',{'students':students})