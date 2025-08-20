from django import forms
from .models import Post

# class Post_Form(forms.Form):
#     title=forms.CharField()
#     content=forms.CharField()
#     created_at=forms.TimeField(widget=forms.HiddenInput, required=False)
#     updated_at=forms.TimeField(widget=forms.TimeInput(attrs={'type':'time'}))
#     is_published=forms.BooleanField()

class Post_Form(forms.ModelForm):
    class Meta:
        model=Post
        fields=['title','content','created_at','updated_at','is_published']

