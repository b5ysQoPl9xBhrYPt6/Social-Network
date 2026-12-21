from django import forms
from user_app.models import User
from profile_app.models import Profile
from django.utils import timezone

class SignatureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["signature", "pseudonym", "is_image_signature", "is_text_signature"]

class ProfileCardForm(forms.ModelForm):
    avatar = forms.ImageField()

    class Meta:
        model = User
        fields = ["username"]

class PersonalDataForm(forms.ModelForm):
    birth_date = forms.DateField()
    
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get("birth_date")

        if birth_date >= timezone.now():
            raise forms.ValidationError("Будьласка, введiть корректну дату народження")
        
        return birth_date

