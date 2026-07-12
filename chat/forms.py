from django import forms


class ChatForm(forms.Form):

    message = forms.CharField(
        label="",
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Type your message..."
            }
        )
    )