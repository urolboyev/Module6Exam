from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest
from django.shortcuts import render, redirect

from news.models import CustomUser, Post, Comment


# Create your views here.
def registration_view(request: HttpRequest):
    match request.method:
        case 'GET':
            return render(request, 'register.html')

        case 'POST':
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            username = request.POST.get('username')
            email = request.POST.get('email')
            password1 = request.POST.get('password1')
            password2 = request.POST.get('password2')

            query_set = CustomUser.objects.filter(username=username)
            if query_set.exists():
                messages.info(request, 'Bunday username mavjud!')
                return redirect('register')

            query_set = CustomUser.objects.filter(email=email)
            if query_set.exists():
                messages.info(request, 'Bunday email mavjud!')
                return redirect('register')

            if password1 != password2:
                messages.info(request, 'Parollar bir biriga mos emas! Qaytadan kiriting.')
                return redirect('register')

            CustomUser.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password1
            )
            return redirect('login')

def login_view(request: HttpRequest):
    match request.method:
        case 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')

            query_set = CustomUser.objects.filter(username=username)
            if not query_set.exists():
                messages.info(request, 'Bunday hisob mavjud emas.')
                return redirect('login')

            if not query_set.get().check_password(password):
                messages.info(request, 'Parol xato!')
            login(request, query_set.get())
            return redirect('dashboard')



        case 'GET':
            return render(request, 'login.html')

@login_required
def dashboard_view(request: HttpRequest):
    posts = Post.objects.all()
    context = {
        'posts': posts
    }
    return render(request, 'dashboard.html', context=context)

@login_required
def create_post_view(request: HttpRequest):
    match request.method:
        case 'GET':
            return render(request,  'create_post.html')

        case 'POST':
            title = request.POST.get('title')
            content = request.POST.get('content')
            is_published = request.POST.get('is_published')
            Post.objects.create(
                title=title,
                content=content,
                is_published=bool(is_published),
                author_id=request.user
            )

            return redirect('dashboard')

@login_required
def delete_post_view(request: HttpRequest, post_id: int):
    Post.objects.filter(id=post_id).delete()
    return redirect('dashboard')

@login_required
def logout_view(request: HttpRequest):
    logout(request)
    return redirect('login')

@login_required
def post_detail_view(request: HttpRequest, post_id: int):
    post = Post.objects.filter(id=post_id).get()
    comments = Comment.objects.filter(post_id=post_id).all()
    context = {
        'post': post,
        'comments': comments
    }
    return render(request, 'post_detail.html', context)

@login_required
def comment_view(request: HttpRequest, post_id):
    content = request.POST.get('content')
    post = Post.objects.filter(id=post_id).get()
    Comment.objects.create(
        content=content,
        author_id=request.user,
        post_id=post
    )
    return redirect('post_detail', post_id)
