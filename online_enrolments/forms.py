from django import forms
from .models import Profilesss,Schools
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm    

class StudentForm(forms.ModelForm):
    class Meta:
        model = Profilesss
        fields = ['ProfileId', 'Names', 'Password','Email', 'Profile_pic']


    def clean_ProfileId(self):
        ProfileId = self.cleaned_data.get('ProfileId')
        if len(ProfileId) < 9:
            raise forms.ValidationError('sample: 023A-00000')
        return ProfileId
    

class StudentForm1(forms.ModelForm):
    class Meta:
        model = Schools
        fields = ['Elementary', 'Highschool', 'Senior_Highschool','Address', 'Year_graduate']


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Required. Enter valid email')

    class Meta:
        model = User
        fields = ['username','email','password1', 'password2']
