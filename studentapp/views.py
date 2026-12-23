from django.shortcuts import render, redirect, get_object_or_404

from django.core.paginator import Paginator

from django.contrib.auth import authenticate

from django.contrib.auth import login as auth_login

from django.contrib.auth import logout as auth_logout

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from django.contrib.auth.models import User

from django.db.models import Q

from .forms import (
    StudentForm,
    StudentRegistrationForm,
    NoteForm,
    HomeworkForm
)

from .models import (
    Student,
    Note,
    Homework
)


# ==========================================
# HOME
# ==========================================

def home(request):

    return render(

        request,

        'home.html'

    )


# ==========================================
# ABOUT
# ==========================================

def about(request):

    return render(

        request,

        'about.html'

    )


# ==========================================
# ADMIN LOGIN
# ==========================================

def login(request):

    if request.method == 'POST':

        username = request.POST.get(

            'username'

        )

        password = request.POST.get(

            'password'

        )

        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user is not None:

            auth_login(

                request,

                user

            )

            # Student user
            if hasattr(user, 'student'):

                return redirect(

                    'student_dashboard'

                )

            # Admin/staff user
            return redirect(

                'admin_dashboard'

            )

        else:

            return render(

                request,

                'login.html',

                {

                    'error':
                    'Invalid username or password.'

                }

            )

    return render(

        request,

        'login.html'

    )


# ==========================================
# ADMIN REGISTRATION
# ==========================================

def register(request):

    if request.method == 'POST':

        username = request.POST.get(

            'username'

        )

        email = request.POST.get(

            'email'

        )

        password = request.POST.get(

            'password'

        )

        confirm_password = request.POST.get(

            'confirm_password'

        )

        if not username or not email or not password or not confirm_password:

            return render(

                request,

                'register.html',

                {

                    'error':
                    'All fields are required.'

                }

            )

        if password != confirm_password:

            return render(

                request,

                'register.html',

                {

                    'error':
                    'Passwords do not match.'

                }

            )

        if User.objects.filter(

            username=username

        ).exists():

            return render(

                request,

                'register.html',

                {

                    'error':
                    'Username already exists.'

                }

            )

        if User.objects.filter(

            email=email

        ).exists():

            return render(

                request,

                'register.html',

                {

                    'error':
                    'Email is already registered.'

                }

            )

        User.objects.create_user(

            username=username,

            email=email,

            password=password

        )

        messages.success(

            request,

            'Registration successful. You can now login.'

        )

        return redirect(

            'login'

        )

    return render(

        request,

        'register.html'

    )


# ==========================================
# STUDENT REGISTRATION
# ==========================================

def student_register(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(

            request.POST

        )

        if form.is_valid():

            student_id = form.cleaned_data[

                'student_id'

            ]

            username = form.cleaned_data[

                'username'

            ]

            email = form.cleaned_data[

                'email'

            ]

            password = form.cleaned_data[

                'password'

            ]

            student = Student.objects.get(

                student_id=student_id

            )

            user = User.objects.create_user(

                username=username,

                email=email,

                password=password

            )

            student.user = user

            student.save()

            messages.success(

                request,

                'Student registration successful. You can now login.'

            )

            return redirect(

                'student_login'

            )

    else:

        form = StudentRegistrationForm()

    return render(

        request,

        'student_register.html',

        {

            'form': form

        }

    )


# ==========================================
# STUDENT LOGIN
# ==========================================

def student_login(request):

    if request.method == 'POST':

        username = request.POST.get(

            'username'

        )

        password = request.POST.get(

            'password'

        )

        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user is not None:

            try:

                Student.objects.get(

                    user=user

                )

                auth_login(

                    request,

                    user

                )

                return redirect(

                    'student_dashboard'

                )

            except Student.DoesNotExist:

                return render(

                    request,

                    'student_login.html',

                    {

                        'error':
                        'This account is not connected to a student profile.'

                    }

                )

        else:

            return render(

                request,

                'student_login.html',

                {

                    'error':
                    'Invalid username or password.'

                }

            )

    return render(

        request,

        'student_login.html'

    )


# ==========================================
# LOGOUT
# ==========================================

def logout(request):

    auth_logout(

        request

    )

    messages.success(

        request,

        'You have been logged out successfully.'

    )

    return redirect(

        'login'

    )


# ==========================================
# ADD STUDENT
# ==========================================

@login_required
def add_student(request):

    if request.method == 'POST':

        form = StudentForm(

            request.POST

        )

        if form.is_valid():

            form.save()

            messages.success(

                request,

                'Student added successfully.'

            )

            return redirect(

                'student_list'

            )

    else:

        form = StudentForm()

    return render(

        request,

        'add_student.html',

        {

            'form': form

        }

    )


# ==========================================
# STUDENT LIST
# ==========================================

@login_required
def student_list(request):

    search_query = request.GET.get(

        'search',

        ''

    )

    course_filter = request.GET.get(

        'course',

        ''

    )

    department_filter = request.GET.get(

        'department',

        ''

    )

    students = Student.objects.all()

    if search_query:

        students = students.filter(

            Q(

                name__icontains=search_query

            )

            |

            Q(

                student_id__icontains=search_query

            )

            |

            Q(

                email__icontains=search_query

            )

            |

            Q(

                course__icontains=search_query

            )

            |

            Q(

                department__icontains=search_query

            )

        )

    if course_filter:

        students = students.filter(

            course=course_filter

        )

    if department_filter:

        students = students.filter(

            department=department_filter

        )

    students = students.order_by(

        '-created_at'

    )

    paginator = Paginator(

        students,

        2

    )

    page_number = request.GET.get(

        'page'

    )

    page_obj = paginator.get_page(

        page_number

    )

    courses = Student.objects.values_list(

        'course',

        flat=True

    ).distinct()

    departments = Student.objects.values_list(

        'department',

        flat=True

    ).distinct()

    return render(

        request,

        'student_list.html',

        {

            'students': page_obj,

            'page_obj': page_obj,

            'search_query': search_query,

            'course_filter': course_filter,

            'department_filter': department_filter,

            'courses': courses,

            'departments': departments

        }

    )


# ==========================================
# STUDENT DETAIL
# ==========================================

@login_required
def student_detail(request, id):

    student = get_object_or_404(

        Student,

        id=id

    )

    notes = Note.objects.filter(student=student).order_by('-uploaded_at')

    homeworks = Homework.objects.filter(student=student).order_by('-uploaded_at')

    return render(

        request,

        'student.html',

        {

            'student': student,

            'notes': notes,

            'homeworks': homeworks

        }

    )


# ==========================================
# UPDATE STUDENT
# ==========================================

@login_required
def update_student(request, id):

    student = get_object_or_404(

        Student,

        id=id

    )

    if request.method == 'POST':

        form = StudentForm(

            request.POST,

            instance=student

        )

        if form.is_valid():

            form.save()

            messages.success(

                request,

                'Student details updated successfully.'

            )

            return redirect(

                'student_detail',

                id=student.id

            )

    else:

        form = StudentForm(

            instance=student

        )

    return render(

        request,

        'update_student.html',

        {

            'form': form,

            'student': student

        }

    )


# ==========================================
# DELETE STUDENT
# ==========================================

@login_required
def delete_student(request, id):

    student = get_object_or_404(

        Student,

        id=id

    )

    if request.method == 'POST':

        if student.user:

            student.user.delete()

        student.delete()

        messages.success(

            request,

            'Student deleted successfully.'

        )

        return redirect(

            'student_list'

        )

    return render(

        request,

        'delete_student.html',

        {

            'student': student

        }

    )


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@login_required
def admin_dashboard(request):

    total_students = Student.objects.count()

    total_courses = Student.objects.values(

        'course'

    ).distinct().count()

    total_departments = Student.objects.values(

        'department'

    ).distinct().count()

    total_users = User.objects.count()

    recent_students = Student.objects.order_by(

        '-created_at'

    )[:5]

    return render(

        request,

        'admin_dashboard.html',

        {

            'total_students': total_students,

            'total_courses': total_courses,

            'total_departments': total_departments,

            'total_users': total_users,

            'recent_students': recent_students

        }

    )


# ==========================================
# STUDENT DASHBOARD
# ==========================================

@login_required
def student_dashboard(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    notes = Note.objects.filter(

        student=student

    ).order_by(

        '-uploaded_at'

    )

    homeworks = Homework.objects.filter(

        student=student

    ).order_by(

        '-uploaded_at'

    )

    return render(

        request,

        'student_dashboard.html',

        {

            'student': student,

            'notes': notes,

            'homeworks': homeworks

        }

    )


# ==========================================
# STUDENT PROFILE
# ==========================================

@login_required
def student_profile(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    return render(

        request,

        'student_profile.html',

        {

            'student': student

        }

    )


# ==========================================
# UPLOAD NOTE
# ==========================================

@login_required
def upload_note(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    if request.method == 'POST':

        form = NoteForm(

            request.POST,

            request.FILES

        )

        if form.is_valid():

            note = form.save(

                commit=False

            )

            note.student = student

            note.save()

            messages.success(

                request,

                'Note uploaded successfully.'

            )

            return redirect(

                'student_notes'

            )

    else:

        form = NoteForm()

    return render(

        request,

        'upload_note.html',

        {

            'form': form

        }

    )


# ==========================================
# STUDENT NOTES
# ==========================================

@login_required
def student_notes(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    notes = Note.objects.filter(

        student=student

    ).order_by(

        '-uploaded_at'

    )

    return render(

        request,

        'student_notes.html',

        {

            'notes': notes

        }

    )


# ==========================================
# DELETE NOTE
# ==========================================

@login_required
def delete_note(request, id):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    note = get_object_or_404(

        Note,

        id=id,

        student=student

    )

    if request.method == 'POST':

        note.delete()

        messages.success(

            request,

            'Note deleted successfully.'

        )

        return redirect(

            'student_notes'

        )

    return render(

        request,

        'delete_note.html',

        {

            'note': note

        }

    )


# ==========================================
# STUDENT HOMEWORK
# ==========================================

@login_required
def student_homework(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    homeworks = Homework.objects.filter(

        student=student

    ).order_by(

        '-uploaded_at'

    )

    return render(

        request,

        'student_homework.html',

        {

            'homeworks': homeworks

        }

    )


# ==========================================
# UPLOAD HOMEWORK
# ==========================================

@login_required
def upload_homework(request):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    if request.method == 'POST':

        form = HomeworkForm(

            request.POST,

            request.FILES

        )

        if form.is_valid():

            homework = form.save(

                commit=False

            )

            homework.student = student

            homework.save()

            messages.success(

                request,

                'Homework uploaded successfully.'

            )

            return redirect(

                'student_homework'

            )

    else:

        form = HomeworkForm()

    return render(

        request,

        'upload_homework.html',

        {

            'form': form

        }

    )


# ==========================================
# DELETE HOMEWORK
# ==========================================

@login_required
def delete_homework(request, id):

    student = get_object_or_404(

        Student,

        user=request.user

    )

    homework = get_object_or_404(

        Homework,

        id=id,

        student=student

    )

    if request.method == 'POST':

        homework.delete()

        messages.success(

            request,

            'Homework deleted successfully.'

        )

        return redirect(

            'student_homework'

        )

    return render(

        request,

        'delete_homework.html',

        {

            'homework': homework

        }


    )

def media_diagnostic(request):
    from django.http import JsonResponse
    from django.contrib.auth.decorators import login_required
    from django.utils.decorators import method_decorator
    import os

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    if not (request.user.is_staff or request.user.is_superuser):
        return JsonResponse({"error": "Admin access required"}, status=403)

    def check_files(queryset):
        results = []

        for item in queryset:
            try:
                results.append({
                    "title": item.title,
                    "file_name": item.file.name,
                    "exists_on_render": os.path.isfile(item.file.path)
                })
            except Exception as error:
                results.append({
                    "title": item.title,
                    "file_name": item.file.name,
                    "error": str(error)
                })

        return results

    return JsonResponse({
        "notes": check_files(Note.objects.all()),
        "homework": check_files(Homework.objects.all())
    }, json_dumps_params={"indent": 2})