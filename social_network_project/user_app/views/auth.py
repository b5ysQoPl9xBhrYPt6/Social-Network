from django.forms.models import BaseModelForm
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.views import View
from django.views.generic import CreateView, FormView, TemplateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm, UserChangeForm
from django.contrib.auth import login
from django.shortcuts import redirect
from ..forms import RegistrationForm, VerifyCodeForm, LoginForm, FriendActionForm, FirstLoginForm
from ..models import User, VerifyCode
from profile_app.models import Profile
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.mixins import LoginRequiredMixin
from ..utils.friend_actions import *
from ..utils.get_friend_sections import *


class AuthView(TemplateView):
    template_name = 'user_app/auth.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["regform"] = RegistrationForm()
        context["verifyform"] = VerifyCodeForm()
        context["logform"] = LoginForm()

        context["email"] = self.request.session.get("email")

        return context

class RedirectView(LoginRequiredMixin, View):
    def get(self, request: HttpRequest, *args, **kwargs):
        return redirect("main")

class RegistrationView(CreateView):
    form_class = RegistrationForm

    def form_valid(self, form: BaseModelForm):
        user: User = form.save(commit = False)
        user.is_active = False
        user.save()

        profile = Profile.objects.create(user = user)

        verify_code = VerifyCode.objects.create(code = 0, user = user)
        verify_code.create_code()

        send_mail(
            subject = 'World IT Social Network',
            message = f"Your code: {verify_code.code}",
            from_email = settings.EMAIL_HOST_USER,
            recipient_list = [user.email],
            fail_silently = True
        )

        self.request.session["email"] = user.email

        return JsonResponse({"success": True, "email": user.email})

    def form_invalid(self, form: BaseModelForm):
        return JsonResponse({"success": False, "errors": form.errors})


class VerifyCodeView(FormView):
    form_class = VerifyCodeForm

    def form_valid(self, form: VerifyCodeForm):
        code = ''
        for field_name in form.fields:
            data = form.cleaned_data.get(field_name)
            if not data:
                return JsonResponse({"success": False, "errors": ["Некоторые поля не содержат данных"]})
            code += data
        print(code)
        
        verify_code = VerifyCode.objects.filter(code = code).first()

        if verify_code and verify_code.is_valid():
            verify_code.user.is_active = True
            verify_code.user.save()
            self.request.session.pop("email")
            verify_code.delete()
            return JsonResponse({"success": True})
        else:
            form.add_error(None, "Такого коду не існує, або його час вичерпано")
            return self.form_invalid(form)

    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class CustomLoginView(LoginView):
    form_class = LoginForm
    
    def form_valid(self, form: AuthenticationForm):
        user = form.get_user()

        if not user.is_active:
            form.add_error("general", "Користувач не активний, пiдтвердiть пошту")
            return self.form_invalid(form)
        login(request = self.request, user = user)
        return JsonResponse({"success": True})

    def form_invalid(self, form: AuthenticationForm):
        return JsonResponse({"success": False, "errors": form.errors})

class FirstLoginFormView(LoginRequiredMixin, FormView):
    form_class = FirstLoginForm

    def form_valid(self, form: FirstLoginForm):
        user: User = self.request.user
        user.username = form.cleaned_data.get("username")
        user.profile.pseudonym = form.cleaned_data.get("pseudonym")

        user.save()
        user.profile.save()

        return JsonResponse({"success": True})

    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})