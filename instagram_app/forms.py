from django import forms
from .models import Comment
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['caption', 'image']
        widgets = {
            'caption': forms.Textarea(attrs={
                'placeholder': 'Write your caption...',
                'class': 'w-full p-4 bg-gray-50 text-gray-800 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-purple-500 resize-none h-28 transition'
            })
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': 'Write your comment...',
                'class': 'w-full p-3 bg-gray-50 text-gray-800 rounded-xl border border-gray-300 focus:outline-none focus:ring-2 focus:ring-purple-500 resize-none h-20 transition'
            })
        }
