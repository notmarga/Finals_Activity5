from django import forms
from .models import Course, Subject, Instructor, Parent, Payment

# Existing forms
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course_id','course_code','course_name','units','description']

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['subject_code','subject_name','subject_type','year_level','semester']

# NEW: Instructor Form
class InstructorForm(forms.ModelForm):
    class Meta:
        model = Instructor
        fields = ['first_name', 'last_name', 'contact_number', 'email_address', 'position']

# NEW: Parent Form
class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['full_name', 'home_address', 'occupation', 'contact_number', 'relationship']

# NEW: Payment Form
class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_id', 'student_id', 'amount_paid', 'status']
