from django import forms
from user_app.models import User
from profile_app.models import Profile
from django.utils import timezone

class ProfileImageForm(forms.Form):
    avatar = forms.ImageField(required=False)
    username = forms.CharField(max_length=255, required=True)

        
class MainInfoForm(forms.ModelForm):
    birth_date = forms.DateField()
    
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        
    def __init__(self, user = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
    
    def clean_email(self):
        email = User.objects.normalize_email(self.cleaned_data.get("email")) 
        
        if User.objects.filter(email__iexact=email).exclude(id=self.user.id).exists():
            raise forms.ValidationError("Користувач з такою поштою вже існує")
        
        return email

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get("birth_date")

        if birth_date >= timezone.now().date():
            raise forms.ValidationError("Пожалуйста, введите корректную дату рождения")
        
        return birth_date

class ConfirEmailForm(forms.Form):
    code_1 = forms.CharField(max_length=1, required=True, min_length=1)
    code_2 = forms.CharField(max_length=1, required=True, min_length=1)
    code_3 = forms.CharField(max_length=1, required=True, min_length=1)
    code_4 = forms.CharField(max_length=1, required=True, min_length=1)
    code_5 = forms.CharField(max_length=1, required=True, min_length=1)
    code_6 = forms.CharField(max_length=1, required=True, min_length=1)

    def __init__(self, request = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.request = request
    
    def clean_code(self):
        code = ''
        for field_name in self.fields:
            data = self.cleaned_data.get(field_name)
            if not data:
                return forms.ValidationError("Некоторые поля не содержат данных")
            code += data

        session = self.request.session
        email_data = session.get("email_change")
        
        if not email_data:
            raise forms.ValidationError("Спочатку вкажіть нову пошту")
        
        if timezone.now().timestamp() - email_data["created_at"] > 300:
            del session["email_change"]
            raise forms.ValidationError("Час коду вичерпано")

        if code != email_data["code"]:
            email_data["attempts"] += 1
            if email_data["attempts"] > 5:
                del session["email_change"]
                raise forms.ValidationError("Кількість спроб вичерпано")
            session["email_change"] = email_data
            raise forms.ValidationError("Не вірний код")
            
        if User.objects.filter(email__iexact=email_data["email"]).exclude(id=self.request.user.id).exists():
            raise forms.ValidationError("Користувач з такою поштою вже існує")
        return code
class SignatureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["pseudonym", "is_image_signature", "is_text_signature"] # "signature"
