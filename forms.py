from django import forms
from django.forms.widgets import DateInput
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from .models import Book, Bookshelf, ReadingChallenge, BookComment

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='Username', max_length=150)
    password = forms.CharField(label='Password', widget=forms.PasswordInput)

class AddBookshelfForm(forms.ModelForm):

    class Meta(object):
        model = Bookshelf
        fields = [
            "name",
            "background_color"
        ]

        labels = {
            "name": "Bookshelf name",
            "background_color": "Bookshelf background colour",
        }

        widgets = {
            "user": forms.HiddenInput(),
            'background_color': forms.TextInput(attrs={'type': 'color'}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Bookshelf name"}),
        }


class AddBookForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super(AddBookForm, self).__init__(*args, **kwargs)
        self.fields['bookshelf'].queryset = Bookshelf.objects.filter(user=user)

    class Meta(object):
        model = Book
        fields = [
            "user",
            "title",
            "description",
            "author",
            "release_date",
            "bookshelf",
            "genre",
            "date_started",
            "date_finished",
            "background_color",
        ]

        labels = {
            "title": "Book Title",
            "description": "Book Description (Optional)",
            "author": "Author",
            "release_date": "Release Date",
            "bookshelf": "Bookshelf",
            "genre": "Genre(s)",
            "date_started": "Start Date",
            "date_finished": "Finish Date",
            "background_color": "Book background colour",
        }

        widgets = {
            "user": forms.HiddenInput(),
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter book title"}),
            "author": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter author name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Enter book description (optional)"}),
            "release_date": DateInput(attrs={"type": "date", "class": "form-control", "placeholder": "YYYY-MM-DD"}), 
            "bookshelf": forms.Select(attrs={"type": "date", "class": "form-control", "placeholder": "Bookshelf"}), 
            "genre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Book genre(s)"}),
            "date_started": DateInput(attrs={"type": "date", "class": "form-control", "placeholder": "YYYY-MM-DD"}), 
            "date_finished": DateInput(attrs={"type": "date", "class": "form-control", "placeholder": "YYYY-MM-DD"}), 
            'background_color': forms.TextInput(attrs={'type': 'color'}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Enter book description (optional)"}),
        }

        help_texts = {
            "genre": "Please list any genres associated with the book, separating them with a comma.",
            "date_started": "Date you started the book, leave blank if not started yet.",
            "date_finished": "Date you finished the book, leave blank if not finished yet.",
        }


class CreateReadingChallengeForm(forms.ModelForm):
    class Meta(object):
        model = ReadingChallenge
        fields = [
            "user",
            "title",
            "goal_number",
            "description",
            "start_date",
            "end_date",
        ]

        labels = {
            "title": "Challenge Title",
            "goal_number": "Challenge Goal",
            "description": "Challenge Description",
            "start_date": "Start Date",
            "end_date": "End Date",
        }

        widgets = {
            "user": forms.HiddenInput(),
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter challenge title"}),
            "goal_number": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Challenge goal"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Enter challenge description"}),
            "start_date": DateInput(attrs={"type": "date", "class": "form-control", "placeholder": "YYYY-MM-DD"}), 
            "end_date": DateInput(attrs={"type": "date", "class": "form-control", "placeholder": "YYYY-MM-DD"}), 
        }

        help_text = {
            "bookshelf": "Add book to a bookshelf",
        }

    def clean(self):
        cleaned_data = super().clean()
        goal_number = cleaned_data.get("goal_number")
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")

        if goal_number is None or goal_number <= 0:
            self.add_error('goal_number', "Please select a goal number of at least 1.")

        if start_date and end_date and end_date < start_date:
            self.add_error('end_date', "End date must be after start date.")

        return cleaned_data
    

class BookCommentForm(forms.ModelForm):

    class Meta(object):
        model =  BookComment
        fields = [
            "comment",
        ]

        labels = {
            "comment": "Comment",
        }

        widgets = {
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 5, "placeholder": "Enter comment"}),
        }