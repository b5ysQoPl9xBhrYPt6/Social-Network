from django.http import JsonResponse
from django.shortcuts import render
from django.views.generic import CreateView, ListView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from .forms import PostForm
from .models import *

class CreatePostView(LoginRequiredMixin, CreateView):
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

class UserPostView(TemplateView):
    template_name = 'post_app/user_posts.html'
    

class MainPageView(ListView, LoginRequiredMixin):
    template_name = "post_app/main.html"
    model = Post
    context_object_name = "posts"
    paginate_by = 3

    def get_context_data(self):
        context = super().get_context_data()
        context['tags'] = Tag.objects.all()[:10]
        return context

    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            page_number = request.GET.get("page", 1)

            print(request.GET.get("self"))
            if "self" in request.GET:
                posts = Post.objects.filter(author = request.user)
                print(posts)
            else:
                posts = Post.objects.all()

            paginator = Paginator(posts, self.paginate_by)

            if int(page_number) > paginator.num_pages:
                return JsonResponse({"success": False})

            post_list = paginator.get_page(page_number)
            html = render_to_string(template_name = "post_app/particles/post_list.html", context = {"posts": post_list}, request = request)

            return JsonResponse({
                "success": True,
                "html": html
            })

        return super().get(request, *args, **kwargs)

class MyPostsView(ListView):
    template_name = "post_app/user_posts.html"
    model = Post
    context_object_name = "posts"
    paginate_by = 3


    def get(self, request, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            page_number = request.GET.get("page", 1)
            posts = Post.objects.filter(request.user)
            paginator = Paginator(posts, self.paginate_by)

            if int(page_number) > paginator.num_pages:
                return JsonResponse({"success": False})

            post_list = paginator.get_page(page_number)
            html = render_to_string(template_name = "post_app/particles/post_list.html", context = {"posts": post_list}, request = request)

            return JsonResponse({
                "success": True,
                "html": html
            })

        return super().get(request, *args, **kwargs)