from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Post, Category


def home(request):
    posts = Post.objects.all().order_by('-likes')[:5]
    return render(request, "home.html", {"posts": posts})


def add_post(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        category_id = request.POST.get("category")

        category = Category.objects.get(id=category_id)

        Post.objects.create(
            title=title,
            content=content,
            category=category
        )

        return redirect("home")

    categories = Category.objects.all()
    return render(request, "add_post.html", {"categories": categories})


def like_post(request, post_id):
    post = Post.objects.get(id=post_id)
    post.likes += 1
    post.save()
    return redirect("home")
