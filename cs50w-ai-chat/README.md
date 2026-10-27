# CS50W Final Project - Chat Project

#### Video Demo:  <https://youtu.be/wDm9kK2WVro>

#### Welcome to the Chat Project! This is a Django chatbot. The chatbot allows users to interact with an AI assistant, asking questions and receiving responses in a conversational manner.

## How it Works

When a user interacts with the chatbot, they are presented with a chat interface where they can enter their queries. The chatbot processes the user's input and generates a response using the OpenAI API. The response is then displayed on the screen, simulating a conversation with the AI assistant.

The chatbot's behavior is influenced by the selected personality or the custom personality created by the user. Users can customize the behavior and adjust the temperature, controlling the randomness of the chatbot's responses. The chatbot utilizes advanced natural language processing techniques to understand and generate meaningful responses based on the given query and context.

The project also provides features for managing user profiles, allowing users to update their personal information such as name, email, and password. The chat history page displays the first entry for each unique personality, providing a glimpse of past conversations.

## Distinctiveness and Complexity

This project satisfies the distinctiveness and complexity requirements through the following features:

- Implementation of a chatbot logic using the OpenAI API.
- User authentication and profile management using an authentication package.
- Ability to save and display chat history for each user.
- Dynamic personality selection and customization.
- Integration of various Django components like models, forms, and views.
- Use of Django templates and rendering JSON responses.
- Use of Javascript to dynamically update the web pages.
- Mobile responsive website.

## File Structure and Description

- `models.py`: Contains the Django models for User, ChatLog, and PersonalityOption.
- `forms.py`: Includes the Django forms for PersonalitySelectionForm, ChatForm, and ProfileForm.
- `views.py`: Defines the Django views for different functionalities of the chatbot.
- `urls.py`: Define the routing of the application, determining which view function should be called based on the URL requested by the user
- `templates/`: Contains the HTML templates used for rendering the chat pages.
- `static/`: Stores static files like CSS, JavaScript, and images.

1. `models.py`

    These models define the structure and relationships of the data stored in the database. They allow you to manage users, track conversations, and associate personalities with the chatbot's behavior.

    1. User:
        * This model extends the built-in AbstractUser model provided by Django's authentication system.
        * It represents a user of the application and includes fields such as username, email, first_name, and last_name.

    2. ChatLog:
        * This model represents the conversation history between a user and the chatbot.
        * It has the following fields:
            * user (ForeignKey): Represents the user who engaged in the conversation.
            * timestamp (DateTimeField): Stores the date and time when the conversation occurred.
            * query (TextField): Stores the user's query or message.
            * response (TextField): Stores the chatbot's response to the user's query.
            * personality_option (ForeignKey): Represents the selected personality option for the conversation.

    3. PersonalityOption:
        * This model represents the available personality options for the chatbot.
        * It has the following fields:
            * user (ForeignKey): Represents the user who created the personality option.
            * name (CharField): Stores the name of the personality option.
            * behavior (TextField): Represents the behavior or characteristics associated with the personality option.
            * temperature (FloatField): Stores the temperature value used to control the chatbot's response randomness.
            * personality (CharField): Represents the personality associated with the option.

2. `forms.py`

    These forms define the fields and validation rules necessary for the chatbot's functionality and user interaction.

    1. PersonalitySelectionForm:
        * This form is used to select a personality option for the chatbot.
        * It includes the following fields:
            * personality (ChoiceField): Allows the user to select a predefined personality from a list of choices.
            * custom_personality (CharField): Provides an optional field for entering a custom personality.

    2. ChatForm:
        * This form is used to collect the user's query and additional information for the chatbot.
        * It includes the following fields:
            * query (CharField): Allows the user to enter their query or message.
            * name (CharField): Represents the name associated with the chatbot's personality option.
            * behavior (CharField): Allows the user to specify the desired behavior or characteristics.
            * temperature (FloatField): Enables the user to adjust the AI response randomness using a range input.

    3. ProfileForm:
        * This form is used to update the user's profile information.
        * It includes the following fields:
            * username (CharField): Represents the user's username.
            * email (CharField): Stores the user's email address.
            * first_name (CharField): Allows the user to provide their first name.
            * last_name (CharField): Allows the user to provide their last name.

3. `views.py`

    These views handle various functionalities of the chatbot, including user interaction, chat history retrieval, profile management, and API endpoints. They integrate with the models, forms, and external chatbot logic to provide a complete user experience.

    * index:
        * This view renders the initial page of the website. It serves as the landing page for the user.
    
    * chat_page:
        * This view handles the chat page where users can select a personality option, provide a query, and additional information.
        * It retrieves the data from the forms and performs the chatbot logic using the perform_chatbot_logic function.
        * The chat log and personality options are saved in the database, and a JSON response is returned containing the saved chat log and personality options.
    
    * continue_conversation:
        * This view allows users to continue a conversation with the chatbot by providing an ongoing query.
        * It retrieves the conversation history, concatenates it, and performs chatbot logic to generate a response.
        * The new query and response are saved as a chat log entry in the database, and a JSON response is returned.
    
    * perform_chatbot_logic:
        * This function performs the chatbot logic and generates the chatbot's response.
        * It uses the OpenAI API or any other chatbot implementation to generate the response based on the provided query and conversation history.
    
    * get_conversation_history:
        * This function retrieves the conversation history for a specific user and personality name.
        * It filters the chat logs and personality options based on the user and name, and returns the conversation history as a list.
    
    * concatenate_conversation:
        * This function takes a conversation history as input and concatenates it into a single string.
        * It is used to prepare the conversation history for chatbot logic and generating a response.
    
    * profile:
        * This view handles the profile page where users can view and update their personal information.
        * It allows users to update their username, email, first name, and last name.
    
    * delete_user:
        * This view handles the deletion of a user's profile from the website.
        * It deletes the user's data from the database and redirects to the homepage.
    
    * get_username:
        * This API fetches the username to use in the behavior textarea form.
        * It returns a JSON response with the username of the authenticated user.
    
    * history:
        * This view retrieves the chat history for the current user.
        * It retrieves the first entry for each unique name in the chat logs and stores them in a list.
    
    * conversation_history:
        * This view retrieves the conversation history for a specific chat log entry.
        * It retrieves all the chat logs with the same user and name as the given entry.
        * The queries and responses from the conversation are stored in a list and rendered in the conversation_history.html template.

4. `urls.py`
    This file is responsible for defining the URL patterns and mapping them to the corresponding views.

    1. path("", views.index, name="index"): This pattern maps the root URL to the index view function in the views.py file.

    2. path("profile/", views.profile, name='profile'): This pattern maps the URL with the path "profile/" to the profile view function. It is used to load and update the profile page of the user.

    3. path("delete-user/", views.delete_user, name="delete_user"): This pattern maps the URL with the path "delete-user/" to the delete_user view function. It is used to delete the request user from the database.

    4. path('chat-page/', views.chat_page, name='chat_page'): This pattern maps the URL with the path "chat-page/" to the chat_page view function. It is used to load the page to interact with the chat.

    5. path('history/', views.history, name='history'): This pattern maps the URL with the path "history/" to the history view function. It is used to load the history page.

    6. path('conversation-history/<int:id>', views.conversation_history, name='conversation_history'): This pattern maps the URL with the path "conversation-history/int:id" to the conversation_history view function. It is used to load the conversation history page, where the id parameter represents the ID of the conversation.

    7. path('get-username/', views.get_username, name='get_username'): This pattern maps the URL with the path "get-username/" to the get_username view function. It is an API call used to get the user's name.

    8. path("continue-conversation/<str:name>/<str:query>", views.continue_conversation, name="continue_conversation"): This pattern maps the URL with the path "continue-conversation/str:name/str:query" to the continue_conversation view function. It is an API call used to continue the conversation with the specified bot name and user query.

5. `templates/`

    These templates work in conjunction with the views to render the appropriate content and provide a user-friendly interface for interacting with the chatbot, viewing chat history, and managing the user's profile.


    * layout.html:
        * This template serves as the base layout for all other templates.
        * It includes the common elements like the HTML structure, navigation bar, and container div.
        * Other templates extend this layout and provide their specific content within the designated blocks.

    * index.html:
        * This template is rendered by the index view and serves as the landing page of the website.
        * It contains an introductory content, a brief description of the chatbot, and an option to get started with the chat.

    * chat_page.html:
        * This template is rendered by the chat_page view and represents the chat page of the website.
        * It includes the chatbot interface where users can select a personality option, provide a query, and additional information.
        * The form fields and buttons are defined to capture user input, and the resulting conversation is displayed in the chat window.
        * Users may reply and make additional queries to the chatbot based on the chatbots previous answer.

    * history.html:
        * This template is rendered by the history view and displays the chat history for the current user.
        * It shows a list of chat history entries, displaying the main query, personality, AI expert name, and timestamp.
        * Users can click on each entry to view the conversation history for that specific chat log.

    * conversation_history.html:
        * This template is rendered by the conversation_history view and displays the conversation history for a specific chat log entry.
        * It shows the queries and responses from the conversation, presented in a list format.
        * The chat log entry ID is passed to this template to retrieve the corresponding conversation history.

    * profile.html:
        * This template is rendered by the profile view and represents the profile page of the website.
        * It displays the user's profile information like username, email, first name, and last name.
        * Users can update their profile information using the form fields provided in the template.

6. `static/`

    * Image Folder: The image folder is a directory within the static folder that is used to store images used for rendering the templates.

    * styles.css / styles.scss:
        * styles.css: This file is a CSS file that contains the styles and layout rules for the HTML templates. It defines how the elements in the templates should be displayed, including their colors, fonts, sizes, spacing, and other visual properties.
        * styles.scss: This file is a SCSS file, which is a superset of CSS with additional features and syntax. This file is the source file where the styles is defined and organized using the enhanced SCSS syntax.

    * chat_page.js
        1. Personality Selection:
            * The code starts by selecting the personality and custom personality input elements from the DOM.
            When the personality selection changes, an event listener is triggered.
            * If the selected personality is "Custom," the custom personality input is made editable by setting the readOnly attribute to false.
            Otherwise, if a different personality is selected, the custom input is cleared and made read-only again.
        
        2. Textarea Resizing:
            * The code selects the textarea element with the class "custom-input" from the DOM.
            * An event listener is added to the textarea for the "input" event.
            * Whenever the text in the textarea changes, the listener function is called.
            * Inside the function, the height of the textarea is reset to "auto" to allow for proper resizing.
            * Then, the height is set to the scrollHeight of the content, ensuring that all text is visible without scrolling.
        
        3. Disabling First Option:
            * The code selects the first option of the personality select field and disables it.
            * This prevents the user from selecting the initial default option, ensuring that a valid personality option is chosen.
            
        4. Fetching User's Name:
            * The code makes a GET request to the server endpoint "/get-username/" to fetch the user's name using the Fetch API.
            * If the request is successful, the response data containing the username is extracted.
            * The behavior of the textarea element and the personality select element is then modified based on the selected personality and the retrieved username.
            * The selected personality determines the behavior description to be displayed in the textarea.
            * When the personality select element changes, the behavior description in the textarea is updated accordingly.
            
        5. Chat Form Submission Handling:
            * The code selects the chat form element from the DOM and adds an event listener for the "submit" event.
            * When the form is submitted, the listener function is called.
            * Inside the function, an AJAX request is made to the server using XMLHttpRequest.
            * The form data is collected using the FormData object, and the request is sent to the server.
            * If the response status is 200 (OK), the response data containing the chat log and personality option data is parsed.
            * The user's query and the chatbot's response are extracted from the response data.
            * The chat log is displayed on the page by creating and appending message elements to the chat-answers div.
            * After the form is submitted, the form elements and the "Select Personality" button are disabled.
            * A "Start New Chat" button is created, replacing the "Select Personality" button.
            * When the "Start New Chat" button is clicked, the conversation is reset, allowing the user to start a new chat.
        
        6. Replies Form Submission Handling:
            * The code selects the replies form element from the DOM and adds an event listener for the "submit" event.
            * When the form is submitted, the listener function is called.
            * Inside the function, an AJAX request is made to the server using XMLHttpRequest.
            * The form data is collected using the FormData object, and the request is sent to the server.
            * If the response status is 200 (OK), the response data containing the updated conversation is parsed.
            * The user's query and the chatbot's response are extracted from the response data.
            * The updated conversation is displayed on the page by creating and appending message elements to the chat-answers div.
            * The user's query textarea is cleared.
            * This functionality allows the user to continue the conversation by submitting additional queries and receiving responses from the chatbot.

## Installation and Setup

1. Clone the repository to your local machine.
2. Create a virtual environment and activate it.
3. Install the project dependencies using pip install -r requirements.txt.
4. Set up the database by running python manage.py migrate.
5. Start the development server using python manage.py runserver.
6. Access the application in your web browser at http://localhost:8000.
7. Follow the on-screen instructions to interact with the chatbot and explore the various functionalities.

## How to Run the Application

1. Start the development server using `python manage.py runserver`.
2. Access the application in your web browser at `http://localhost:8000`.
3. Follow the on-screen instructions to interact with the chatbot.

## Additional Information

- The chatbot logic is implemented in the `perform_chatbot_logic` function in `views.py`.
- The OpenAI API key is required to use the chatbot logic and should be set as an environment variable.
- User profiles can be managed and updated in the profile page accessible from the navigation bar.
- The chat history page displays the first entry for each unique name in the chat logs.
- Conversations can be continued by providing a name and query in the continue conversation view.