from django import forms
from django.contrib.auth.forms import UserCreationForm, SetPasswordMixin, AuthenticationForm
from .models import User
from profile_app.models import Profile

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(
        label = 'Елекронна пошта',
        widget = forms.EmailInput(attrs = {"placeholder": "you@example.com"})
    )
    password1, password2 = SetPasswordMixin.create_password_fields("Пароль", "Пітвердити")

    class Meta:
        model = User
        fields = ["email"]
    

class VerifyCodeForm(forms.Form):
    code_1 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code1"})
    )
    code_2 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code2"})
    )
    code_3 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code3"})
    )
    code_4 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code4"})
    )
    code_5 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code5"})
    )
    code_6 = forms.CharField(
        max_length = 1,
        required = True,
        widget = forms.TextInput(attrs = {"id": "code6"})
    )
    

class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label = "Електронна пошта",
        widget = forms.EmailInput(attrs = {"placeholder": "you@example.com"})
    )
    password = forms.CharField(
        widget = forms.PasswordInput(attrs = {"placeholder": "Пароль"}),
        label = "Пароль"
    )

class FriendActionForm(forms.Form):
    id = forms.ModelChoiceField(
        queryset = User.objects.all()
    )
    type = forms.ChoiceField(choices = [
        ("add", "add"),
        ("accept", "accept"),
        ('reject', "reject"),
        ('ignore', "ignore"),
        ('remove', "remove")
    ])

class FirstLoginForm(forms.ModelForm):
    pseudonym = forms.CharField(max_length = 30)

    class Meta:
        model = User
        fields = ["username"]

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not username:
            raise forms.ValidationError("Введіть ім'я користувача")
        username = username.strip()

        if User.objects.filter(username__iexact = username).exists():
           raise forms.ValidationError("Користувач з таким ім'ям вже існує")  

        return username

    def clean_pseudonym(self):
        pseudonym = self.cleaned_data.get('pseudonym')
        if pseudonym and pseudonym.strip() and Profile.objects.filter(pseudonym__iexact = pseudonym.strip()).exists():
            raise forms.ValidationError("Користувач з таким псевдонімом вже існує")  

        return pseudonym