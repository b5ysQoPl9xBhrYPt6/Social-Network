from django.http import JsonResponse
from django.shortcuts import render
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import PostForm
from .models import *

# class MainPageView(LoginRequiredMixin, TemplateView):
class MainPageView(TemplateView):
    template_name = 'post_app/main.html'

    def get_context_data(self):
        return {
            "tags": Tag.objects.all()[:10]
        }

# class CreatePostView(LoginRequiredMixin, CreateView):
class CreatePostView(CreateView):
    form_class = PostForm
    http_method_names = ["post"]
    template_name = "post_app/postform.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['author'] = self.request.user
        return kwargs

    def form_valid(self, form: PostForm):
        form.save()
        return JsonResponse({"success": True})

    def form_invalid(self, form: PostForm):
        return JsonResponse({"success": False, "errors": form.errors})
    