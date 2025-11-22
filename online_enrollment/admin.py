from django.contrib import admin
from .models import TestingDatabase, Parent, Course, Subject, Payment, Instructor


admin.site.register(TestingDatabase)
admin.site.register(Parent)
admin.site.register(Course)
admin.site.register(Subject)
admin.site.register(Payment)
admin.site.register(Instructor)

