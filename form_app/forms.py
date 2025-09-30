from django import forms
from django.core import validators


class ContactForm(forms.Form):
    name = forms.CharField(label="Enter your Name:")
    email = forms.EmailField(label = "User Email")
    # age = forms.IntegerField()
    # weight = forms.FloatField()
    # balance = forms.DecimalField()
    # age = forms.CharField()
    # check = forms.BooleanField()
    # birthday = forms.CharField()
    # appointment = forms.CharField()
    # CHOICES = [('S', 'Small'), ('M', 'Medium'), ('L', 'Large')]
    # size = forms.ChoiceField(choices=CHOICES)
    # MEAL = [('P', 'Pepperoni'), ('M', 'Mashroom'), ('B', 'Beef')]
    # pizza = forms.MultipleChoiceField(choices=MEAL)
    file = forms.FileField()



# class StudentForm(forms.Form):
#     name = forms.CharField()
#     email = forms.CharField()
#     age = forms.IntegerField()
#     weight = forms.FloatField()
#     balance = forms.DecimalField()
#     check = forms.BooleanField()
#     birthday = forms.DateField()
#     appointment = forms.CharField(widget=forms.DateInput(attrs= {'type' : 'datetime-local'}))
#     file = forms.FileField()


#     def clean(self):
#         cleaned_data =  super().clean()
#         valName = self.cleaned_data['name']
#         valEmail = self.cleaned_data['email']

#         if len(valName) < 10:
#             raise forms.ValidationError('Enter at least 10 character')



def len_check(value):
    if len(value) < 10:
        raise forms.ValidationError("Enter a value at least 10 chars")

class StudentData(forms.Form):
    name =forms.CharField(
        validators=[validators.MinLengthValidator(10, message='Enter a name with at least 10 characters')])
    
    email =forms.CharField(
        widget=forms.EmailInput,
        validators=[validators.EmailValidator(message="Enter a valid Email")])
    
    age = forms.IntegerField(
        validators=[validators.MaxValueValidator(34, message="age must be maximum 34"),
                    validators.MinValueValidator(24, message="age must be at least 24")])
    
    file = forms.FileField(
        validators=[validators.FileExtensionValidator(allowed_extensions=['pdf','png'], message = '.pdf .png Only')])
    
    text = forms.CharField(
        widget=forms.TextInput, validators=[len_check])