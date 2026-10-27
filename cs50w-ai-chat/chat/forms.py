from django import forms
from .models import User


PERSONALITY_CHOICES = [
    ('', '--------'),
    ('architect', 'Architect'),
    ('artist', 'Artist'),
    ('chef', 'Chef'),
    ('doctor', 'Doctor'),
    ('engineer', 'Engineer'),
    ('financial advisor', 'Financial Advisor'),
    ('journalist', 'Journalist'),
    ('lawyer', 'Lawyer'),
    ('musician', 'Musician'),
    ('photographer', 'Photographer'),
    ('scientist', 'Scientist'),
    ('teacher', 'Teacher'),
    ('trip planner', 'Trip Planner'),
    ('custom', 'Custom'),
]

class PersonalitySelectionForm(forms.Form):
    personality = forms.ChoiceField(choices=PERSONALITY_CHOICES)
    custom_personality = forms.CharField(
        max_length=128,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Select the Custom personality type to enable this option'}))


class ChatForm(forms.Form):
    query = forms.CharField(label='Query', widget=forms.TextInput(attrs={'placeholder': 'Enter your query'}))
    name = forms.CharField(label='Name', max_length=128)
    behavior = forms.CharField(label='Behavior', widget=forms.Textarea(attrs={'rows': 7}))
    temperature = forms.FloatField(
        widget=forms.NumberInput(attrs={'type': 'range', 'step': '0.1', 'min': '0', 'max': '1'}),
        help_text='Temperature controls the randomness of the chatbot responses. Lower values make the responses more focused and deterministic, while higher values make them more random and creative.'
    )


class ProfileForm(forms.ModelForm):
    """Class that creates the form to update the profile information"""
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
        widgets = {
            'email': forms.TextInput(attrs={'readonly':True}),
            'username': forms.TextInput(attrs={'placeholder': ''}),
        }