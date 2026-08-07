from django.db import models

from django.contrib.auth.models import User


class Student(models.Model):

    user = models.OneToOneField(

        User,

        on_delete=models.CASCADE,

        null=True,

        blank=True

    )

    student_id = models.CharField(
    max_length=20
)
    name = models.CharField(

        max_length=100

    )

    email = models.EmailField()

    phone = models.CharField(

        max_length=10

    )

    course = models.CharField(

        max_length=50

    )

    year = models.CharField(

        max_length=20

    )

    gender = models.CharField(

        max_length=10

    )

    address = models.TextField()

    date_of_birth = models.DateField(

        null=True,

        blank=True

    )

    department = models.CharField(

        max_length=100,

        default=''

    )

    admission_date = models.DateField(

        null=True,

        blank=True

    )

    created_at = models.DateTimeField(

        auto_now_add=True,

        null=True

    )

    updated_at = models.DateTimeField(

        auto_now=True

    )

    def __str__(self):

        return self.name


class Note(models.Model):

    student = models.ForeignKey(

        Student,

        on_delete=models.CASCADE,

        related_name='notes'

    )

    title = models.CharField(

        max_length=200

    )

    subject = models.CharField(

        max_length=100

    )

    file = models.FileField(

        upload_to='student_notes/'

    )

    uploaded_at = models.DateTimeField(

        auto_now_add=True

    )

    def __str__(self):

        return self.title


class Homework(models.Model):

    student = models.ForeignKey(

        Student,

        on_delete=models.CASCADE,

        related_name='homeworks'

    )

    title = models.CharField(

        max_length=200

    )

    subject = models.CharField(

        max_length=100

    )

    file = models.FileField(

        upload_to='student_homework/'

    )

    uploaded_at = models.DateTimeField(

        auto_now_add=True

    )

    def __str__(self):

        return self.title