from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from chat.models import Conversation, ChatMessage
from chat.forms import ChatForm
from chat.gemini import ask_gemini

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
        print("POST DATA:", request.POST)
        print("=" * 50)
        print("POST REQUEST")
        print("Conversation ID:", conversation.id)

        form = ChatForm(request.POST)

        if form.is_valid():
            print("FORM IS VALID")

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
            print("Saved user message")

            print(
                ChatMessage.objects.filter(
                    conversation=conversation
                ).count()
            )

            conversation_messages = ChatMessage.objects.filter(
                 conversation=conversation
                 ).order_by("created_at")

            maya_reply = ask_gemini(conversation_messages)

            # Save Maya message
            print("Saved user message")
            ChatMessage.objects.create(
                conversation=conversation,
                sender="ai",
                message=maya_reply
            )
            print("Saved AI message")

            print(
                ChatMessage.objects.filter(
                    conversation=conversation
                ).count()
            )

            return redirect("conversation", conversation.id)
        else:
            print("FORM IS NOT VALID")
            print(form.errors)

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
    print("Conversation:", conversation.id)
    print("Messages:", messages.count())
    return render(request, "dashboard/dashboard.html",context)

@login_required
def new_chat(request):

    conversation = Conversation.objects.create(
        user=request.user,
        title="New Chat"
    )

    return redirect("conversation", conversation.id)

@login_required
def delete_chat(request, conversation_id):

    conversation = Conversation.objects.get(
        id=conversation_id,
        user=request.user
    )

    conversation.delete()

    return redirect("dashboard")