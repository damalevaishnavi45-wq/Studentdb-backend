
from django.urls import path

from . import views


urlpatterns = [

    # =========================
    # PUBLIC PAGES
    # =========================

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'about/',
        views.about,
        name='about'
    ),

    # =========================
    # ADMIN AUTHENTICATION
    # =========================

    path(
        'login/',
        views.login,
        name='login'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'logout/',
        views.logout,
        name='logout'
    ),

    # =========================
    # ADMIN DASHBOARD
    # =========================

    path(
        'admin-dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    # =========================
    # ADMIN STUDENT MANAGEMENT
    # =========================

    path(
        'students/add/',
        views.add_student,
        name='add_student'
    ),

    path(
        'students/',
        views.student_list,
        name='student_list'
    ),

    path(
        'students/<int:id>/',
        views.student_detail,
        name='student_detail'
    ),

    path(
        'students/<int:id>/edit/',
        views.update_student,
        name='update_student'
    ),

    path(
        'students/<int:id>/delete/',
        views.delete_student,
        name='delete_student'
    ),

    # =========================
    # STUDENT AUTHENTICATION
    # =========================

    path(
        'student/register/',
        views.student_register,
        name='student_register'
    ),

    path(
        'student/login/',
        views.student_login,
        name='student_login'
    ),

    # =========================
    # STUDENT PANEL
    # =========================

    path(
        'student/dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),

    path(
        'student/profile/',
        views.student_profile,
        name='student_profile'
    ),

    # =========================
    # STUDENT NOTES
    # =========================

    path(
        'student/notes/upload/',
        views.upload_note,
        name='upload_note'
    ),

    path(
        'student/notes/',
        views.student_notes,
        name='student_notes'
    ),

    path(
        'student/notes/<int:id>/delete/',
        views.delete_note,
        name='delete_note'
    ),

    # =========================
    # STUDENT HOMEWORK
    # =========================

    path(
        'student/homework/upload/',
        views.upload_homework,
        name='upload_homework'
    ),

    path(
        'student/homework/',
        views.student_homework,
        name='student_homework'
    ),

    path(
        'student/homework/<int:id>/delete/',
        views.delete_homework,
        name='delete_homework'
    ),

    # =========================
    # TEMPORARY MEDIA DIAGNOSTIC
    # =========================

    path(
        'admin/media-diagnostic/',
        views.media_diagnostic,
        name='media_diagnostic'
    ),

]
