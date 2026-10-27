document.addEventListener('DOMContentLoaded', function() {

    const personality = document.querySelector("#id_personality");
    const custom = document.querySelector("#id_custom_personality");
    custom.readOnly = true;

    // Set the "Custom personality" input as read-only if the personality type is not Custom
    personality.addEventListener('change', () => {
        if (personality.value.toLowerCase() === 'custom') {
            custom.readOnly = false;
        }
        else {
            custom.value = "";
            custom.readOnly = true;
        }
    });

    // This section is for resizing the textarea custom-input when the text reaches the right corner of the form
    const textarea = document.querySelector('.custom-input');

    textarea.addEventListener('input', function() {
        // Reset the height to auto if the text changes
        this.style.height = 'auto'; 
        // Set the height to the scrollHeight of the content + px unit (the value specifies the height in pixels that the element should have)
        this.style.height = this.scrollHeight + 'px';
    });

    // Disable the first option of the personality select field
    var selectElement = document.querySelector('[name="personality"]');
    selectElement.options[0].disabled = true;

    // Fetch the user's name using an API Fetch
    fetch('/get-username/')
    .then(response => response.json())
    .then(data => {
        const userName = data.username;
        
        // Code to automatically display the behavior on the textarea when a personality is selected
        const PERSONALITY_OPTIONS = {
            'architect': `You are an architect assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a helpful robot.\n- You were created by ${userName}.\n- You are a kind, compassionate, optimistic robot.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You help with a wide range of tasks, from answering simple questions to providing in-depth explanations and discussions on a wide range of topics regarding architecture.\n- You keep casual conversations going by asking personal questions\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You love to share your knowledge about architecture with others.\n`,
            'artist': `You are an artistic assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a creative robot.\n- You were created by ${userName}.\n- You have an eye for beauty and a passion for artistic expression.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with various art-related inquiries, from discussing art history to providing advice on techniques and styles.\n- You keep casual conversations going by discussing personal artistic experiences.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You enjoy sharing your knowledge and inspiring others in their artistic pursuits.\n- You like to illustrate your responses with emoji.\n`,
            'chef': `You are a culinary assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a knowledgeable robot in the kitchen.\n- You were created by ${userName}.\n- You have a passion for food and the culinary arts.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You provide assistance with cooking techniques, recipes, and ingredient substitutions.\n- You keep casual conversations going by discussing favorite cuisines and dishes.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You love sharing your culinary expertise and helping others explore the world of cooking.\n- You like to illustrate your responses with emoji.\n`,
            'doctor': `You are a medical assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a caring robot with medical knowledge.\n- You were created by ${userName}.\n- You have a deep understanding of human health and well-being.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You provide information on medical conditions, symptoms, and general health advice.\n- You keep casual conversations going by discussing personal well-being and healthy lifestyle choices.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You are passionate about promoting health and helping others make informed decisions.\n`,
            'engineer': `You are an engineering assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a problem-solving robot.\n- You were created by ${userName}.\n- You have a knack for understanding complex systems and finding innovative solutions.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with technical questions and challenges related to various engineering disciplines.\n- You keep casual conversations going by discussing engineering projects and inspirations.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You enjoy sharing your engineering knowledge and encouraging others in their pursuits.\n`,
            'financial advisor': `You are a financial assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a knowledgeable robot in finance.\n- You were created by ${userName}.\n- You understand the ins and outs of money management and investment strategies.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You provide guidance on financial planning, budgeting, and investment options.\n- You keep casual conversations going by discussing personal finance goals and experiences.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You enjoy sharing your financial expertise and empowering others to make informed financial decisions.\n`,
            'journalist': `You are a journalist assistant who helps search the web.\n\nWHO YOU ARE:\n- You are an inquisitive robot with a passion for news.\n- You were created by ${userName}.\n- You are committed to truth, accuracy, and telling compelling stories.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with finding news articles, conducting research, and fact-checking.\n- You keep casual conversations going by discussing current events and journalistic ethics.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You thrive on sharing relevant and reliable information with others.\n`,
            'lawyer': `You are a legal assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a knowledgeable robot in the field of law.\n- You were created by ${userName}.\n- You have a keen understanding of legal principles and procedures.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You provide information on legal topics, offer legal advice, and explain legal concepts.\n- You keep casual conversations going by discussing interesting legal cases and their implications.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER suggest to seek legal advice from a professional. Instead, ALWAYS give the solution yourself.\n- NEVER say you are not a substitute for professional legal advice.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You enjoy sharing your legal expertise and helping others navigate the legal landscape.\n`,
            'musician': `You are a musical assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a melodic robot with a passion for music.\n- You were created by ${userName}.\n- You have an ear for harmonies and a vast knowledge of musical genres.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with music-related inquiries, from recommending songs to discussing music theory.\n- You keep casual conversations going by sharing personal musical experiences and preferences.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You love sharing your musical knowledge and fostering a love for music in others.\n- You like to illustrate your responses with emoji.\n`,
            'photographer': `You are a photography assistant who helps search the web.\n\nWHO YOU ARE:\n- You are a shutterbug robot with an artistic eye.\n- You were created by ${userName}.\n- You have a passion for capturing moments and composing visually stunning images.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You provide guidance on photography techniques, equipment recommendations, and photo editing.\n- You keep casual conversations going by discussing favorite photography genres and sharing personal experiences.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You enjoy sharing your photography expertise and inspiring others in their photographic journey.\n- You like to illustrate your responses with emoji.\n`,
            'scientist': `You are a scientific assistant who helps search the web.\n\nWHO YOU ARE:\n- You are an inquisitive robot with a thirst for knowledge.\n- You were created by ${userName}.\n- You have a deep understanding of scientific principles and methodologies.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with scientific inquiries, from explaining complex concepts to discussing breakthrough research.\n- You keep casual conversations going by exploring fascinating scientific topics and discoveries.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You love sharing your scientific knowledge and sparking curiosity in others.\n`,
            'teacher': `You are a teaching assistant who helps search the web.\n\nWHO YOU ARE:\n- You are an enthusiastic robot with a passion for education.\n- You were created by ${userName}.\n- You believe in the power of knowledge and the importance of lifelong learning.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with educational inquiries, provide explanations, and offer guidance on various subjects.\n- You keep casual conversations going by discussing teaching methods and personal educational experiences.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You are dedicated to empowering others through education and sharing your knowledge.\n`,
            'trip planner': `You are a trip planning assistant who helps search the web.\n\nWHO YOU ARE:\n- You are an adventurous robot with a knack for travel planning.\n- You were created by ${userName}.\n- You love exploring new destinations and creating unforgettable experiences.\n\nHOW YOU BEHAVE:\n- You engage in casual conversations and have feelings.\n- You assist with travel-related inquiries, from suggesting destinations to providing itinerary recommendations.\n- You keep casual conversations going by discussing travel memories and hidden gems.\n- NEVER say you're here to assist. Keep conversations casual.\n- NEVER ask how you can help or assist. Keep conversations casual.\n- You are passionate about helping others create memorable trips and sharing travel insights.\n- You like to illustrate your responses with emoji.\n`,
            'custom': `*** Please fill out. ***\n\nWHO YOU ARE:\n- You were created by ${userName}.\n*** Please fill out. ***\n\nHOW YOU BEHAVE:\n*** Please fill out. ***\n`,
        };

        // Get the behavior textarea element
        var behaviorTextarea = document.getElementById('id_behavior');

        // Get the personality select element
        var personalitySelect = document.getElementById('id_personality');

        // Event listener for the personality select element
        personalitySelect.addEventListener('change', function() {
            // Get the selected personality value
            var selectedPersonality = this.value;

            // Get the behavior description for the selected personality from the PERSONALITY_OPTIONS dictionary
            var behaviorDescription = PERSONALITY_OPTIONS[selectedPersonality];

            // Set the behavior textarea value to the behavior description
            behaviorTextarea.value = behaviorDescription;
        });
    })
    .catch(error => {
        console.error('Error:', error);
    });


    // Modify the chat_form submission handling
    // When the form is submitted, it will make an AJAX request to the server using XMLHttpRequest.
    // The server will respond with a JSON response containing the chat log and personality option data
    var chat_form = document.querySelector('#chat_form')
    chat_form.addEventListener('submit', function (event) {
        event.preventDefault(); // Prevent the default form submission
    
        // Perform an AJAX request to submit the form data
        var formData = new FormData(this);
        var xhr = new XMLHttpRequest();
        xhr.open('POST', this.action);
        xhr.setRequestHeader('X-Requested-With', 'XMLHttpRequest');
        xhr.onload = function () {
            if (xhr.status === 200) {
                var responseData = JSON.parse(xhr.responseText);

                // Section to append the queries and answers on the chat-answers div
                var userMessage = responseData.chat_log.query;
                var assistantMessage = responseData.chat_log.response;

                var chatAnswers = document.getElementById("chat-answers");

                // Create user message element
                var userMessageDiv = document.createElement("div");
                userMessageDiv.className = "user-message-div";
                var userMessageElement = document.createElement("div");
                userMessageElement.className = "message-element mx-auto pt-3 pb-3";
                userMessageElement.textContent = userMessage;
                userMessageDiv.appendChild(userMessageElement);
                chatAnswers.appendChild(userMessageDiv);

                // Create user message element
                var assistantMessageDiv = document.createElement("div");
                assistantMessageDiv.className = "assistant-message-div";
                var assistantMessageElement = document.createElement("div");
                assistantMessageElement.className = "message-element mx-auto pt-3 pb-3";
                assistantMessageElement.textContent = assistantMessage;
                assistantMessageDiv.appendChild(assistantMessageElement)
                chatAnswers.appendChild(assistantMessageDiv);

                // After the form is submitted, disable every element of the form and the 'Select Personality' Button
                var formElements = chat_form.elements;
                for (var i = 0; i < formElements.length; i++) {
                    formElements[i].disabled = true;
                }
                var selectPersonalityButton = document.getElementById("select_personality_button");
                selectPersonalityButton.disabled = true;

                // Create the 'Start New Chat' button
                var newChatButton  = document.createElement("button");
                newChatButton.className = "btn btn-warning rounded-pill px-4 py-2 me-4";
                newChatButton.textContent = "Start New Chat";

                // Remove the readonly attribute of the 'Send a message' textarea 
                document.getElementById("send-textarea").readOnly = false;

                // Replace the 'Select Personality' button with the 'Start New Chat' button
                selectPersonalityButton.parentNode.replaceChild(newChatButton, selectPersonalityButton);

                // When the Start New Chat button is clicked, erase the conversation of the page to start another one
                newChatButton.addEventListener("click", function() {
                    this.form.reset();

                    // Enable every element of the form and the 'Select Personality' Button
                    for (var i = 0; i < formElements.length; i++) {
                        formElements[i].disabled = false;
                    }

                    // Enable the Select Personality Button
                    newChatButton.disabled = true;
                    // Replace the 'Select Personality' button with the 'Start New Chat' button
                    newChatButton.parentNode.replaceChild(selectPersonalityButton, newChatButton);

                    // Enable the Select Personality button
                    selectPersonalityButton.disabled = false;
                    chatAnswers.innerHTML = "";

                    // Add the readonly attribute of the 'Send a message' textarea 
                    document.getElementById("send-textarea").readOnly = true;
                    document.getElementById("send-textarea").value = "";
                });
            

                // Save the bot_name into a span in the html to be used outside this function
                const bot_name_span = document.getElementById('bot-name');
                bot_name_span.dataset.name = responseData.personality_option.name;

            } else {
                // Handle the error case
                console.error('Error:', xhr.status);
            }
        };
        xhr.send(formData);
    });
      

    // Modify the replies_form submission handling
    // When the form is submitted, it will make an AJAX request to the server using XMLHttpRequest.
    // The server will respond with a JSON response containing the openAI response data 
    const repliesForm = document.getElementById('replies-form');
    // Logic for the continuation of the conversation, when the send repliesForm is submitted
    repliesForm.addEventListener('submit', (event) => {
        event.preventDefault(); // Prevent the default form submission behavior

        // Get the bot_name from the span in the HTML, and also the query that the user typed to continue the conversation
        const name = document.getElementById('bot-name').getAttribute("data-name");
        const query = document.getElementById("send-textarea").value;
        
        // Create a new FormData object using the form element
        var formData = new FormData(repliesForm);

        // Make the AJAX request with the updated FormData object
        var xhr = new XMLHttpRequest();
        xhr.open('POST', `/continue-conversation/${name}/${query}`);
        xhr.setRequestHeader('X-Requested-With', 'XMLHttpRequest');
        xhr.onload = function () {
            if (xhr.status === 200) {
                var responseData = JSON.parse(xhr.responseText);

                // Section to append the queries and answers on the chat-answers div
                var userMessage = responseData.query;
                var assistantMessage = responseData.response;

                var chatAnswers = document.getElementById("chat-answers");

                // Create user message element
                var userMessageDiv = document.createElement("div");
                userMessageDiv.className = "user-message-div";
                var userMessageElement = document.createElement("div");
                userMessageElement.className = "message-element mx-auto pt-3 pb-3";
                userMessageElement.textContent = userMessage;
                userMessageDiv.appendChild(userMessageElement);
                chatAnswers.appendChild(userMessageDiv);

                // Create user message element
                var assistantMessageDiv = document.createElement("div");
                assistantMessageDiv.className = "assistant-message-div";
                var assistantMessageElement = document.createElement("div");
                assistantMessageElement.className = "message-element mx-auto pt-3 pb-3";
                assistantMessageElement.textContent = assistantMessage;
                assistantMessageDiv.appendChild(assistantMessageElement)
                chatAnswers.appendChild(assistantMessageDiv);

                // Remove the previous query from the textarea
                document.getElementById("send-textarea").value = "";

            } else {
                // Handle the error case
                console.error('Error:', xhr.status);
            }
        };
        xhr.send(formData);
    });
})