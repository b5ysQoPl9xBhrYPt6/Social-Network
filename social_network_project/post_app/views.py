from django.http import HttpRequest, JsonResponse
from django.shortcuts import render, redirect
from urllib.parse import urlencode
from django.urls import reverse
from django.views import View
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
    template_name = "post_app/profile.html"
    model = Post
    context_object_name = "posts"
    paginate_by = 3

    def get_context_data(self):
        context = super().get_context_data()
        context['tags'] = Tag.objects.all()[:10]

        id = self.request.GET.get("id")
        if id != None:
            context['profile'] = User.objects.get(pk = id)
        else:
            context['profile'] = self.request.user
        
        return context

    def get(self, request:HttpRequest, *args, **kwargs):
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            page_number = request.GET.get("page", 1)

            print(request.GET)
            if "id" in request.GET:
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
                "html": html,
            })

        return super().get(request, *args, **kwargs)

class MyPostsView(View):
    def get(self, request: HttpRequest, *args, **kwargs):
        url = reverse("main")
        params = urlencode({"id": request.user.pk})
        return redirect(f"{url}?{params}")

class ProfileView(MainPageView):
    template_name = "post_app/profile.html"
    
    def get_queryset(self):
        author = User.objects.filter(id = self.request.get('profile_id')).first()
        return Post.objects.filter(author=author).order_by("id")

    def get_context_data(self):
        context =  super().get_context_data()
        author = User.objects.filter(id = self.kwargs.get('profile_id')).first()
        context["profile"] = author
        context["friend_status"] = get_friend_status(self.request.user, author)
        return context