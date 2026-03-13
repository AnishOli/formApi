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
    
