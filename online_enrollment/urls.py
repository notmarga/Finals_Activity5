from django.urls import path
from . import views

urlpatterns = [
    # EXISTING
    path('subjects/', views.student_subject, name="student_subject"),
    path('course/', views.student_course, name="student_course"),
    path('parent/', views.student_parent, name="student_parent"),
    path('payment/', views.student_payment, name="student_payment"),
    path('instructor/', views.student_instructor, name="student_instructor"),

    path('course_list/', views.course_list, name="course_list"),
    path('addcourse/', views.add_course, name="add_course"),
    path('courses/edit/<int:pk>/', views.edit_course, name="edit_course"),
    path('courses/delete/<int:id>/', views.delete_course, name='delete_course'),

    path('subject_list/', views.subject_list, name="subject_list"),
    path('addsubject/', views.add_subject, name="add_subject"),
    path('subject/edit/<int:pk>/', views.edit_subject, name="edit_subject"),
    path('subject/delete/<int:id>/', views.delete_subject, name='delete_subject'),

    # NEW: Instructor URLs
    path('instructor_list/', views.instructor_list, name="instructor_list"),
    path('addinstructor/', views.add_instructor, name="add_instructor"),
    path('instructor/edit/<int:pk>/', views.edit_instructor, name="edit_instructor"),
    path('instructor/delete/<int:id>/', views.delete_instructor, name='delete_instructor'),

    # NEW: Parent URLs
    path('parent_list/', views.parent_list, name="parent_list"),
    path('addparent/', views.add_parent, name="add_parent"),
    path('parent/edit/<int:pk>/', views.edit_parent, name="edit_parent"),
    path('parent/delete/<int:id>/', views.delete_parent, name='delete_parent'),

    # NEW: Payment URLs
    path('payment_list/', views.payment_list, name="payment_list"),
    path('addpayment/', views.add_payment, name="add_payment"),
    path('payment/edit/<int:pk>/', views.edit_payment, name="edit_payment"),
    path('payment/delete/<int:id>/', views.delete_payment, name='delete_payment'),
]
