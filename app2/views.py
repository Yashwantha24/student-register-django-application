from django.shortcuts import redirect, render
from .models import Student
from .forms import StudentForm
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})     
def  add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'create.html', {'form': form})
def update_student(request, pk):
    student = Student.objects.get(pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'update.html', {'form': form})