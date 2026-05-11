from django.shortcuts import render
from .models import User, Post
from .models import User, Post, Category
from .models import User, Post, Category, Comment

def main(request):
    return render(request, 'main.html')


def users(request):
    all_users = User.objects.all()

    context = {
        'all_users': all_users,
    }

    return render(request, 'users.html', context)


def blogs(request):
    all_blogs = Post.objects.all()

    context = {
        'all_blogs': all_blogs,
    }

    return render(request, 'blogs.html', context)
def categories(request):
    all_categories = Category.objects.all()

    context = {
        'all_categories': all_categories,
    }

    return render(request, 'categories.html', context)
def comments(request):
    all_comments = Comment.objects.all()

    context = {
        'all_comments': all_comments,
    }

    return render(request, 'comments.html', context)

def blogdetails(request, id):
    blog = Post.objects.get(id=id)

    context = {
        'blog': blog,
    }

    return render(request, 'blogdetails.html', context)