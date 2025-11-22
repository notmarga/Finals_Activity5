from django.db import models

# Create your models here.
class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Parent(models.Model):
    full_name = models.CharField(max_length=100)
    home_address = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    contact_number = models.IntegerField()
    relationship = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.full_name} {self.home_address} {self.occupation} {self.contact_number} {self.relationship}"

class Course(models.Model):
    course_id = models.CharField(max_length=20)
    course_code = models.CharField(max_length=30)
    course_name = models.CharField(max_length=50)
    units = models.IntegerField()
    description = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.course_id} {self.course_code} {self.course_name} {self.units} {self.description}"

class Subject(models.Model):
    subject_code = models.CharField(max_length=30)
    subject_name = models.CharField(max_length=50)
    subject_type = models.CharField(max_length=50)
    year_level = models.IntegerField()
    semester = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.subject_code} {self.subject_name} {self.subject_type} {self.year_level} {self.semester}"

class Payment(models.Model):
    payment_id = models.CharField(max_length=20)
    student_id = models.CharField(max_length=20)
    amount_paid = models.IntegerField()
    payment_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.payment_id} {self.student_id} {self.amount_paid} {self.payment_date} {self.status}"

class Instructor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20)
    email_address = models.EmailField(max_length=100)
    position = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.contact_number} {self.email_address} {self.position}"