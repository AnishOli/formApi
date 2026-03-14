# Django Form API — Built-in Validation Demo

A simple Django project to understand how Django's Form API works and how it handles **data validation automatically** without writing manual checks.

---

## Project Structure

```
formapi/
├── formapi/          # Project config
│   ├── settings.py
│   ├── urls.py
├── formApp/          # App
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── formApp/
│           └── form.html
└── manage.py
```

---

## Setup

```bash
django-admin startproject project
cd project
python manage.py startapp formApi
```

Add `formApi` to `INSTALLED_APPS` in `settings.py`:

```python
INSTALLED_APPS = [
    ...
    'formApi',
]
```

---

## Model — `formApp/models.py`

```python
from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=200)
    age=models.IntegerField()
    password=models.CharField(max_length=200)
    gender=models.CharField(max_length=50)
    subject=models.CharField(max_length=50)
    
    class Meta:
        db_table='Student Information'
        managed= True
        verbose_name='Student data'
        verbose_name_plural='All Student'
        ordering = ['name']
        
    def __str__(self):
        return self.name
```

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Form — `formApp/forms.py`

> This is the core of the demo. Django Form handles all validation for you.

```python
from django import forms

GENDER_FIELDS=(
    ('male','Male'),
    ('female','Female'),
)

SUBJECT_FIELDS=(
    ('Java','Java'),
    ('Python','Python'),
    ('C#','C#'),
    ('dotnet','dotnet'),
)
class StudentForm(forms.Form):
    name=forms.CharField(max_length=20,min_length=3,label="Your full name",widget=forms.TextInput(attrs={
        'class':'form-control',
        'placeholder':'Enter Username',
    }))
    age=forms.IntegerField(widget=forms.NumberInput(attrs={
        'class':'form-control',
        'placeholder':'Enter your age'
    }))
    password=forms.CharField(widget=forms.PasswordInput(attrs={
        'class':'form-control',
    }))
    gender=forms.ChoiceField(choices=GENDER_FIELDS)
    subject=forms.MultipleChoiceField(choices=SUBJECT_FIELDS,widget=forms.CheckboxSelectMultiple)
    

```

### What Django validates automatically (no manual code needed):
| Field    | Auto-validated                              |
|----------|---------------------------------------------|
| `name`   | Required, max_length, min_length            |
| `age`    | Required, is integer, min_value, max_value  |
| `gender` | Required, must be in choices list           |
| `subject`| Required, must be in choices list           |

---

## View — `formApp/views.py`

```python
from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student

# Create your views here.
#bound and unbounded
def home(request):
    form = StudentForm
    if request.method == "POST":
        form=StudentForm(data=request.POST)
        if form.is_valid():
            name=form.cleaned_data.get('name')
            age=form.cleaned_data.get('age')
            password=form.cleaned_data.get('password')
            gender=form.cleaned_data.get('gender')
            subject=form.cleaned_data.get('subject')
            Student.objects.create(name=name,age=age,password=password,gender=gender,subject=subject)
            return redirect('home')
            
    
    return render(request,'formApi/home.html',{'form':form})
```

---

## URLs — `formApp/urls.py`

```python
from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
]
```

Include in project `formapi/urls.py`:

```python
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('formApi.urls')),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## Templates

**`formApp/form.html`**

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Bootstrap demo</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
  </head>
  <body>
<div class="container">
    <div class="row">
        <div class="col-8 mx-auto alert alert-success">
            <h1 class="alert alert-secondary text-center">Student Information</h1>
             <form action="" method="POST">
              {% csrf_token %}
    {{form}}
    <button class="btn btn-primary" type="submit">Submit</button>
 </form>
        </div>
    </div>
</div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>
  </body>
</html>
```



## How Validation Works (The Key Point)

```
User submits form
       ↓
form = StudentForm(request.POST)
       ↓
form.is_valid()  ←── Django runs these automatically:
   ├── Field-level: required, type, min/max, choices
   ├── Field clean methods: clean_<fieldname>() if defined
   └── Form-level: clean() for cross-field rules
       ↓
  True → form.cleaned_data  →  safe to use / save
  False → form.errors        →  re-render with error messages
```

No `if not name`, no `if age < 0`, no manual error dictionaries. Django handles it all.

---

## Run

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` — try submitting the form with missing or invalid data to see Django's validation in action.
