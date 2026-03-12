from django import forms
from .models import Page, Message

class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ['title', 'content']

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['receiver', 'text']