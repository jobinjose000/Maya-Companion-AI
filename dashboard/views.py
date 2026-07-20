from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from chat.models import Conversation, ChatMessage
from chat.forms import ChatForm


@login_required
def dashboard(request, conversation_id=None):

    # Load the selected conversation
    if conversation_id:

        conversation = Conversation.objects.get(
            id=conversation_id,
            user=request.user
        )

    else:

        conversation = Conversation.objects.filter(
            user=request.user
        ).order_by("-created_at").first()

        if conversation is None:

            conversation = Conversation.objects.create(
                user=request.user,
                title="New Chat"
            )

    if request.method == "POST":

        form = ChatForm(request.POST)

        if form.is_valid():

            user_message = form.cleaned_data["message"]
            # Rename conversation using the first message
            if conversation.title == "New Chat":

                conversation.title = user_message[:40]

                conversation.save()

            # Save user message
            ChatMessage.objects.create(
                conversation=conversation,
                sender="user",
                message=user_message
            )

            # Temporary Maya reply
            maya_reply = (
                f"Hello {request.user.username}! 👋\n\n"
                "I'm Maya, your AI companion.\n"
                "My AI brain isn't connected yet,\n"
                "but it will be very soon! 😊"
            )

            # Save Maya message
            ChatMessage.objects.create(
                conversation=conversation,
                sender="ai",
                message=maya_reply
            )

            return redirect("dashboard")

    else:

        form = ChatForm()

    messages = ChatMessage.objects.filter(
        conversation=conversation
    ).order_by("created_at")

    conversations = Conversation.objects.filter(
        user=request.user).order_by("-created_at")

    context = {
        "form": form,
        "messages": messages,
        "conversation": conversation,
        "conversations": conversations,
    }

    return render(request, "dashboard/dashboard.html", context)

@login_required
def new_chat(request):

    Conversation.objects.create(
        user=request.user,
        title="New Chat"
    )

    return redirect("dashboard")

@login_required
def delete_chat(request, conversation_id):

    conversation = Conversation.objects.get(
        id=conversation_id,
        user=request.user
    )

    conversation.delete()

    return redirect("dashboard")