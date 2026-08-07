from django import forms

from django.contrib.auth.models import User

from .models import Student, Note, Homework


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            'student_id',
            'name',
            'email',
            'phone',
            'date_of_birth',
            'gender',
            'course',
            'department',
            'year',
            'admission_date',
            'address'
        ]

        labels = {

            'student_id': 'Student ID',

            'name': 'Full Name',

            'email': 'Email Address',

            'phone': 'Phone Number',

            'date_of_birth': 'Date of Birth',

            'gender': 'Gender',

            'course': 'Course',

            'department': 'Department',

            'year': 'Academic Year',

            'admission_date': 'Admission Date',

            'address': 'Address'

        }

        widgets = {

            'student_id': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter student ID'
                }

            ),

            'name': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter full name'
                }

            ),

            'email': forms.EmailInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email address'
                }

            ),

            'phone': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number'
                }

            ),

            'date_of_birth': forms.DateInput(

                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }

            ),

            'gender': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter gender'
                }

            ),

            'course': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter course'
                }

            ),

            'department': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter department'
                }

            ),

            'year': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter academic year'
                }

            ),

            'admission_date': forms.DateInput(

                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }

            ),

            'address': forms.Textarea(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter complete address',
                    'rows': 4
                }

            )

        }


class StudentRegistrationForm(forms.Form):

    student_id = forms.CharField(

        max_length=20,

        widget=forms.TextInput(

            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your Student ID'
            }

        )

    )

    username = forms.CharField(

        max_length=150,

        widget=forms.TextInput(

            attrs={
                'class': 'form-control',
                'placeholder': 'Create a username'
            }

        )

    )

    email = forms.EmailField(

        widget=forms.EmailInput(

            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }

        )

    )

    password = forms.CharField(

        widget=forms.PasswordInput(

            attrs={
                'class': 'form-control',
                'placeholder': 'Create a password'
            }

        )

    )

    confirm_password = forms.CharField(

        widget=forms.PasswordInput(

            attrs={
                'class': 'form-control',
                'placeholder': 'Confirm your password'
            }

        )

    )

    def clean_student_id(self):

        student_id = self.cleaned_data['student_id']

        try:

            student = Student.objects.get(

                student_id=student_id

            )

        except Student.DoesNotExist:

            raise forms.ValidationError(

                'Student ID does not exist. Please contact the administrator.'

            )

        if student.user is not None:

            raise forms.ValidationError(

                'This Student ID is already registered.'

            )

        return student_id


    def clean_username(self):

        username = self.cleaned_data['username']

        if User.objects.filter(

            username=username

        ).exists():

            raise forms.ValidationError(

                'This username is already taken.'

            )

        return username


    def clean_email(self):

        email = self.cleaned_data['email']

        if User.objects.filter(

            email=email

        ).exists():

            raise forms.ValidationError(

                'This email is already registered.'

            )

        return email


    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get('password')

        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:

            if password != confirm_password:

                raise forms.ValidationError(

                    'Passwords do not match.'

                )

        return cleaned_data


class NoteForm(forms.ModelForm):

    class Meta:

        model = Note

        fields = [

            'title',

            'subject',

            'file'

        ]

        widgets = {

            'title': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter note title'
                }

            ),

            'subject': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject'
                }

            ),

            'file': forms.ClearableFileInput(

                attrs={
                    'class': 'form-control'
                }

            )

        }


class HomeworkForm(forms.ModelForm):

    class Meta:

        model = Homework

        fields = [

            'title',

            'subject',

            'file'

        ]

        widgets = {

            'title': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter homework title'
                }

            ),

            'subject': forms.TextInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject'
                }

            ),

            'file': forms.ClearableFileInput(

                attrs={
                    'class': 'form-control'
                }

            )

        }