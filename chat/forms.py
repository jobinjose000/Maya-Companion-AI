from django import forms

class ChatForm(forms.Form):
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 3,
            "placeholder": "Type your message...",
            "id": "message-input",
        })
    )