from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    # View to load and update the profile page of the user
    path("profile/", views.profile, name='profile'),
    # View to delete the request user
    path("delete-user/", views.delete_user, name="delete_user"),
    # View to load the page to interact with the Chat
    path('chat-page/', views.chat_page, name='chat_page'),
    # View to load the history page
    path('history/', views.history, name='history'),
    # View to load the conversation history page
    path('conversation-history/<int:id>', views.conversation_history, name='conversation_history'),

    # API call to get the user's name
    path('get-username/', views.get_username, name='get_username'),
    # API call to continue the conversation
    path("continue-conversation/<str:name>/<str:query>", views.continue_conversation, name="continue_conversation"),
]