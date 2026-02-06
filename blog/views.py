from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm


def home(request):
    return render(request, 'blog/home.html')


def posts(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/posts.html', {'posts': posts})


def about(request):
    return render(request, 'blog/about.html')


# ✅ CREATE POST VIEW (ADDED)
@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = Author.objects.get(user=request.user)
            post.save()
            return redirect('posts')
    else:
        form = PostForm()

    return render(request, 'blog/create_post.html', {'form': form})


