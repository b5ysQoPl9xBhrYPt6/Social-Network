from django.shortcuts import render
from django.views.generic import TemplateView

# class MainPageView(LoginRequiredMixin, TemplateView):
class MainPageView(TemplateView):
    template_name = 'post_app/main.html'