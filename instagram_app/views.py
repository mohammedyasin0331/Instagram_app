from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .forms import CommentForm
from .models import Post, Comment

def get_demo_user():
    return User.objects.first()

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "instagram_app/post_list.html", {"posts": posts})

def post_create(request):
   if request.method == "POST":
      user = get_demo_user()
      caption = request.POST.get("caption")
      image = request.FILES.get("image")
      Post.objects.create(user=user,caption=caption,image=image)
      return redirect("post_list")
   return render(request, "instagram_app/post_form.html")

def post_detail(request, id):
    post = get_object_or_404(Post, id=id)  # safer than Post.objects.get()
    comments = Comment.objects.filter(post=post)

    if request.method == "POST":
        text = request.POST.get('text')
        if text and request.user.is_authenticated:
            Comment.objects.create(user=request.user, post=post, text=text)
            return redirect('post_detail', id=post.id)  # after posting comment, reload page

    # This return handles GET requests (or POST with empty text)
    return render(request, 'instagram_app/post_detail.html', {'post': post, 'comments': comments})



def add_comment(request,id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all().order_by('-created_at')

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            return redirect('post_detail', post_id=post.id)
    else:
        form = CommentForm()

    return render(request, "instagram_app/comment_form.html", {
        "form": form,
        "post": post,
        "comments": comments
    })


def like_post(request, id):
    post = get_object_or_404(Post, id=id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('post_detail', id=post.id)


