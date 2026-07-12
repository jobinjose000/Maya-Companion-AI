from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from chat.models import ChatMessage
from chat.forms import ChatForm


@login_required
def dashboard(request):

    if request.method == "POST":

        form = ChatForm(request.POST)

        if form.is_valid():

            # Save user's message
            user_message = form.cleaned_data["message"]

            ChatMessage.objects.create(
                user=request.user,
                sender="user",
                message=user_message
            )

            # Temporary Maya reply
            maya_reply = (
                f"Hello {request.user.username}! 👋\n\n"
                "I'm Maya, your AI companion.\n"
                "My AI brain isn't connected yet, "
                "but it will be very soon! 😊"
            )

            ChatMessage.objects.create(
                user=request.user,
                sender="ai",
                message=maya_reply
            )

            return redirect("dashboard")

    else:

        form = ChatForm()

    messages = ChatMessage.objects.filter(
        user=request.user
    ).order_by("created_at")

    context = {
        "form": form,
        "messages": messages,
    }

    return render(request, "dashboard/dashboard.html", context)