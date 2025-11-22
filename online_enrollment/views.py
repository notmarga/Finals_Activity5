from django.shortcuts import render, redirect, get_object_or_404
from .forms import CourseForm, SubjectForm, ParentForm, PaymentForm, InstructorForm
from .models import Parent, Course, Subject, Payment, Instructor
# Create your views here.

def student_subject(request):
    subject = Subject.objects.all()
    return render (request, 'student_subject.html', {'subject': subject})

def student_course(request):
    course = Course.objects.all()
    return render (request, 'student_course.html', {'course': course})

def student_parent(request):
    parent = Parent.objects.all()
    return render (request, 'student_parent.html', {'parent': parent})

def student_payment(request):
    payment = Payment.objects.all()
    return render (request, 'student_payment.html', {'payment': payment})

def student_instructor(request):
    instructor = Instructor.objects.all()
    return render (request, 'student_instructor.html', {'instructor': instructor})





def course_list(request):
    course = Course.objects.all()
    return render(request, 'student_course.html', {'course':course})

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
        
    else:
        form = CourseForm()
    return render(request, 'add_course.html', {'form': form})

def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)
    if form.is_valid():
        form.save()
        return redirect('course_list')
    return render(request, 'edit_course.html', {'form': form})


def delete_course(request, id):
    course= Course.objects.get(id=id)
    course.delete()
    return redirect('course_list')






def subject_list(request):
    subject = Subject.objects.all()
    return render(request, 'student_subject.html', {'subject':subject})

def add_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'add_subject.html', {'form': form})

def edit_subject(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    form = SubjectForm(request.POST or None, instance=subject)
    if form.is_valid():
        form.save()
        return redirect('subject_list')
    return render(request, 'edit_subject.html', {'form': form})

def delete_subject(request, id):
    subject = Subject.objects.get(id=id)
    subject.delete()
    return redirect('subject_list')




# LIST
def instructor_list(request):
    instructors = Instructor.objects.all()
    return render(request, 'student_instructor.html', {'instructor': instructors})

# ADD
def add_instructor(request):
    if request.method == 'POST':
        form = InstructorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('instructor_list')
    else:
        form = InstructorForm()
    return render(request, 'add_instructor.html', {'form': form})

# EDIT
def edit_instructor(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    form = InstructorForm(request.POST or None, instance=instructor)
    if form.is_valid():
        form.save()
        return redirect('instructor_list')
    return render(request, 'edit_instructor.html', {'form': form})

# DELETE
def delete_instructor(request, id):
    instructor = Instructor.objects.get(id=id)
    instructor.delete()
    return redirect('instructor_list')



# LIST
def parent_list(request):
    parents = Parent.objects.all()
    return render(request, 'student_parent.html', {'parent': parents})

# ADD
def add_parent(request):
    if request.method == 'POST':
        form = ParentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('parent_list')
    else:
        form = ParentForm()
    return render(request, 'add_parent.html', {'form': form})

# EDIT
def edit_parent(request, pk):
    parent = get_object_or_404(Parent, pk=pk)
    form = ParentForm(request.POST or None, instance=parent)
    if form.is_valid():
        form.save()
        return redirect('parent_list')
    return render(request, 'edit_parent.html', {'form': form})

# DELETE
def delete_parent(request, id):
    parent = Parent.objects.get(id=id)
    parent.delete()
    return redirect('parent_list')






# LIST
def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'student_payment.html', {'payment': payments})

# ADD
def add_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('payment_list')
    else:
        form = PaymentForm()
    return render(request, 'add_payment.html', {'form': form})

# EDIT
def edit_payment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    form = PaymentForm(request.POST or None, instance=payment)
    if form.is_valid():
        form.save()
        return redirect('payment_list')
    return render(request, 'edit_payment.html', {'form': form})

# DELETE
def delete_payment(request, id):
    payment = Payment.objects.get(id=id)
    payment.delete()
    return redirect('payment_list')
