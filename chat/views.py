from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import ChatForm
from .models import ChatMessage


@login_required
def chat(request):

    if request.method == "POST":

        form = ChatForm(request.POST)

        if form.is_valid():

            ChatMessage.objects.create(
                user=request.user,
                sender="user",
                message=form.cleaned_data["message"]
            )

            return redirect("chat")

    else:
        form = ChatForm()

    messages = ChatMessage.objects.filter(
        user=request.user
    ).order_by("created_at")

    context = {
        "form": form,
        "messages": messages,
    }

    return render(request, "chat/chat.html", context)