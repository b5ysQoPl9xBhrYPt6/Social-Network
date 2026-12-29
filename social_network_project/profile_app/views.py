from django.shortcuts import render
from django.views.generic import TemplateView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.conf import settings
from .forms import MainInfoForm, ProfileImageForm, SignatureForm ,ConfirEmailForm
from django.http import JsonResponse
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.views import PasswordChangeView
from .models import Profile
from django.core.mail import send_mail
import random
from django.utils import timezone
# Create your views here

class SettingsView(LoginRequiredMixin, TemplateView):
    template_name = "profile_app/settings.html"


class UpdateProfileImageView(LoginRequiredMixin, FormView):
    form_class = ProfileImageForm
    http_method_names = ["post"]
    
    def form_valid(self, form: ProfileImageForm):
        user = self.request.user
        user.username = form.cleaned_data["username"]
        user.save()
        avatar = form.cleaned_data["avatar"]
        if avatar:
            user.profile.avatar = avatar
            user.profile.save()
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class UpdateProfilePasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = "profile_app/particles/profile_password.html"
    http_method_names = ["post"]
    
    def form_valid(self, form):
        form.save()
        update_session_auth_hash(self.request, form.user)
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})
    
class UpdateProfileSignatureView(LoginRequiredMixin, FormView):
    form_class = SignatureForm
    http_method_names = ["post"]
    
    def form_valid(self, form: SignatureForm):
        profile : Profile = self.request.user.profile
        # profile.signature = form.cleaned_data["signature"]
        profile.pseudonym = form.cleaned_data["pseudonym"]
        profile.is_image_signature = form.cleaned_data["is_image_signature"]
        profile.is_text_signature = form.cleaned_data["is_text_signature"]
        profile.save()
        
        return JsonResponse({"success": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})

class UpdateProfileMainInfoView(LoginRequiredMixin, FormView):
    form_class = MainInfoForm
    http_method_names = ["post"]
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs
    
    def form_valid(self, form: MainInfoForm):
        user = self.request.user
        user.first_name = form.cleaned_data["first_name"]
        user.last_name = form.cleaned_data["last_name"]
        user.save()
        profile : Profile = user.profile
        profile.birth_date = form.cleaned_data["birth_date"]
        profile.save()

        new_email = form.cleaned_data["email"] 
        print(new_email)
        if new_email == user.email:
            return JsonResponse({"success": True, "change_email": False})
        
        code = str(random.randint(100000, 999999))
        self.request.session["email_change"] = {
            "code": code,
            "email": new_email,
            "attempts": 0,
            "created_at": timezone.now().timestamp()
        }
        print(self.request.session["email_change"])
        
        send_mail(
            subject="Verify code", 
            message=f"Your code: {code}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[new_email],
            fail_silently=True
        )
        print("EMAIL")
        
        return JsonResponse({"success": True, "change_email": True})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})


class ConfirmEmailChangeView(LoginRequiredMixin, FormView):
    form_class = ConfirEmailForm
    http_method_names = ["post"]
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs
    
    def form_valid(self, form: ConfirEmailForm):
        user = self.request.user
        user.email = self.request.session['email_change']['email']
        user.save()
        
        return JsonResponse({"success": True, "email": user.email})
    
    def form_invalid(self, form):
        return JsonResponse({"success": False, "errors": form.errors})