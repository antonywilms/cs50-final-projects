from django.shortcuts import render, redirect
from .models import User, ChatLog, PersonalityOption
from .forms import PersonalitySelectionForm, ChatForm, ProfileForm
import os
import openai
from dotenv import load_dotenv
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.forms.models import model_to_dict
from django.urls import reverse
from django.db.models import Min

load_dotenv()
api_key = os.getenv("OPENAI_KEY", None)


def index(request):
    """
    This is the view that will show when we enter the site.
    """
    return render(request, "chat/index.html")


@login_required
def chat_page(request):
    """
    This view handles the chat page where the user selects the personality, provides a query, 
    and additional fields. It retrieves the data from the forms and performs the chatbot logic 
    using the perform_chatbot_logic function. It saves the chat log with the retrieved data and 
    returns a JSON response containing the saved chat log and personality options.
    """
    if request.method == 'POST':
        form = PersonalitySelectionForm(request.POST)
        chat_form = ChatForm(request.POST, request.FILES)
        if form.is_valid() and chat_form.is_valid():
            personality = form.cleaned_data['personality']
            custom_personality = form.cleaned_data['custom_personality']
            query = chat_form.cleaned_data['query']
            name = chat_form.cleaned_data['name']
            behavior = chat_form.cleaned_data['behavior']
            temperature = chat_form.cleaned_data['temperature']
            
            if personality == 'custom':
                selected_personality = custom_personality
            else:
                # Retrieve the Personality instance based on the selected personality value
                selected_personality = personality

            # Perform chatbot logic and get the response
            response = perform_chatbot_logic(query, name, behavior, temperature)

            # Save the chat log with the retrieved data
            personality_option = PersonalityOption.objects.create(
                user=request.user,
                name=name,
                behavior=behavior,
                temperature=temperature,
                personality=selected_personality,
            )
            chat_log = ChatLog.objects.create(
                user=request.user,
                query=query,
                response=response,
                personality_option=personality_option,
            )

            # Convert the instances to dictionaries to be able to use them in JSON format
            chat_log_dict = model_to_dict(chat_log)
            personality_option_dict = model_to_dict(personality_option)
            
            # Return the new chat_log 
            return JsonResponse({
                "chat_log": chat_log_dict,
                "personality_option": personality_option_dict,
            })
        
    else:
        form = PersonalitySelectionForm()
        chat_form = ChatForm()
    
        return render(request, "chat/chat_page.html", {
            'form': form,
            'chat_form': chat_form,
        })


def continue_conversation(request, name, query):
    """
    View that lets the user continue a conversation with the chat, once it was already started before 
    with chat_page POST. It uses the input from the user + the conversation history to return answers
    """
    # Retrieve the conversation history
    conversation_history = get_conversation_history(request.user, name)

    # Concatenate the query and response fields from the conversation history
    conversation = concatenate_conversation(conversation_history)

    personality_option = PersonalityOption.objects.filter(name=name).order_by('id').first()
    temperature = personality_option.temperature
    personality = personality_option.personality

    # Perform chatbot logic and get the response
    response = perform_chatbot_logic(query, name, behavior=None, temperature=temperature, conversation=conversation)

    # Create new objects to store the new info
    personality_option = PersonalityOption.objects.create(
        user=request.user,
        name=name,
        behavior="Conversation continuation",
        temperature=temperature,
        personality=personality,
    )
    ChatLog.objects.create(
        user=request.user,
        query=query,
        response=response,
        personality_option=personality_option,
    )

    return JsonResponse({
        "query": query,
        "response": response
        })


def perform_chatbot_logic(query, name=None, behavior=None, temperature=None, conversation=None):
    """
    Function to perform the chatbot logic and generate the response.
    This is where you can use the OpenAI API or any other chatbot implementation.
    """
    # Perform your chatbot logic here and generate the response

    openai.api_key = api_key

    string = f'Your name is {name}.\n {behavior}.\n'

    # If this is the first prompt from a chat, create chatbot
    if conversation == None:
        messages = [
            {"role": "system", "content": string},
            {"role": "user", "content": query},
        ]

    # If the chat was already started, continue the conversation
    else:
        messages = [{"role": "assistant", "content": conversation}]
        messages.append({"role": "user", "content": query})   
        

    response = openai.ChatCompletion.create(
        model='gpt-3.5-turbo',
        messages=messages,
        max_tokens=256,
        temperature=float(temperature),
    )

    # Extract the generated response from the API's result
    generated_response = response['choices'][0]['message']['content']

    return generated_response


def get_conversation_history(user, name):
    """
    Retrieve the conversation history for the given user and name.
    """
    # Filter the ChatLog object that was created by the user and has the unique bot_name
    chat_logs = ChatLog.objects.filter(user=user, personality_option__name=name).order_by('timestamp')
    # Filter the first PersonalityOption object that was created with the unique bot_name
    personality_option = PersonalityOption.objects.filter(name=name).order_by('id').first()

    conversation_history = []

    conversation_history.append(personality_option.behavior)
    for chat_log in chat_logs:
        conversation_history.append(chat_log.query)
        conversation_history.append(chat_log.response)

    return conversation_history


def concatenate_conversation(conversation_history):
    """
    Concatenate the conversation history into a single string.
    """
    conversation = "\n".join(conversation_history)

    return conversation


@login_required
def profile(request):
    """
    This view loads the profile page where the user can see and edit his
    personal information like name, lastname, email, password.
    """
    if request.method == "POST":
        # Take in the data the user submitted and save it as form
        form = ProfileForm(request.POST, instance=request.user)

        # Check if form data is valid (server-side)
        if form.is_valid():
            # Save the updated user data
            form.save()

            # Redirect to the same page to show updated user data
            return redirect('profile')

    else:
        # Pre-fill the ProfileForm with the data from the user
        profileForm = ProfileForm(instance=request.user)

        return render(request, 'chat/profile.html', {
            "profileForm": profileForm,
        })
    

@login_required
def delete_user(request):
    """
    Delete the profile from the website when user clicks on Delete Profile"
    """
    # Check if method is POST
    if request.method == "POST":

        # Delete quiz from the database
        request.user.delete()

        return HttpResponseRedirect(reverse("index"))
    

def get_username(request):
    """
    API to fetch the username to use on the behavior textarea form. 
    It returns a Json with the request.user
    """
    if request.user.is_authenticated:
        username = request.user.username
    else:
        username = None

    return JsonResponse({'username': username})


def history(request):
    """
    Retrieve the chat history for the current user.
    For each unique name, display the first entry in the chat log.
    Render the chat history template with the retrieved data.
    """
    # Get all chat logs for the current user
    chat_logs = ChatLog.objects.filter(user=request.user)

    # Create a dictionary to store the first entry for each unique name
    first_entries = {}

    # Iterate over the chat logs and get the first entry for each unique name
    for chat_log in chat_logs:
        name = chat_log.personality_option.name
        if name not in first_entries:
            first_entries[name] = chat_log

    # Create a list to store the chat history entries
    chat_history = []

    # Iterate over the first entries dictionary and append the entries to the chat history list
    for name, entry in first_entries.items():
        # Get the first query from the conversation
        first_query = entry.query.split('\n')[0].strip()

        # Get the personality and timestamp for the chat log
        personality = entry.personality_option.personality
        timestamp = entry.timestamp

        # Create a history entry dictionary
        entry_dict = {
            'id': entry.id,
            'name': name,
            'title': first_query,
            'personality': personality,
            'timestamp': timestamp,
        }

        # Append the entry to the chat history list
        chat_history.append(entry_dict)

    # Render the history template with the chat history data
    return render(request, 'chat/history.html', {
        'chat_history': chat_history
    })


def conversation_history(request, id):
    """
    Retrieve the conversation history for a specific chat log entry.
    Retrieve all the chat logs with the same user and name as the given entry.
    Create a list to store the queries and responses from the conversation.
    Render the conversation history template with the retrieved conversation data.
    """
    # Retrieve the chat log with the given id
    chat_log = ChatLog.objects.get(id=id)

    # Retrieve all the chat logs with the same user and name
    chat_logs = ChatLog.objects.filter(user=request.user, personality_option__name=chat_log.personality_option.name).order_by('timestamp')

    # Create a list to store the queries and responses
    conversation = []

    # Iterate over each chat log and add the query and response to the conversation list
    for log in chat_logs:
        conversation.append(log.query)
        conversation.append(log.response)

    print(conversation)

    # Render the conversation_history template with the conversation data
    return render(request, "chat/conversation_history.html", {'conversation': conversation})