# accounts/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.http import require_POST
from django.views.decorators.cache import never_cache
from django.utils import timezone

from .models import Bookshelf, Book, ReadingChallenge
from .forms import UserRegisterForm, UserLoginForm, AddBookForm, AddBookshelfForm, CreateReadingChallengeForm, BookCommentForm
from .utils import reading_challenge_percentage


@never_cache
def register(request, template="pageturner/register.html"):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            print("registration complete")
            user = form.save()
            login(request, user)
            return redirect('pageturner:home') 
        else:
            print("form errors", form.errors)
    else:
        form = UserRegisterForm()
    return render(request, template, {'form': form,})

@never_cache
def user_login(request, template="pageturner/login.html"):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('pageturner:home') 
        else:
            print("form errors", form.errors)
    else:
        form = UserLoginForm()
    return render(request, template, {'form': form})

@never_cache
@require_POST
def user_logout(request):
    print("logout")
    logout(request) 
    return redirect('pageturner:home') 

@never_cache
def home(request, template="pageturner/home.html"):
    if not request.user.is_authenticated:
        print("not authenticated")
        return redirect('pageturner:user_login')
    else: 
        print("authenticated")
        bookshelves = Bookshelf.objects.filter(user=request.user)
        books = Book.objects.filter(user=request.user)
        now = timezone.now()
        reading_challenges = ReadingChallenge.objects.filter(
            user=request.user,
            start_date__lte=now,
            end_date__gte=now
        )
        challenge_data = []
        for challenge in reading_challenges:
            if challenge.is_active:
                if challenge.is_active:
                    challenge_data.append({
                        "challenge": challenge,
                        "books_read_in_challenge": challenge.books_read_in_challenge,
                        "progress_percentage": challenge.progress_percentage
                    })
            else:
                print("challenge not active")


    return render(request, template, {"bookshelves":bookshelves, "books":books, "reading_challenges":reading_challenges, "challenge_data":challenge_data})

@never_cache
def create_bookshelf(request, template='pageturner/create_bookshelf_form.html'):
    form = AddBookshelfForm(request.POST, initial={'user': request.user})  
    bookshelves = Bookshelf.objects.filter(user=request.user)
    books = Book.objects.filter(user=request.user)
    print("create_bookshelf")
    if request.method == 'POST' and form.is_valid():
        print("create_bookshelf valid")
        bookbookshelf = form.save(commit=False) 
        bookbookshelf.user = request.user
        bookbookshelf.save() 

        bookshelves = Bookshelf.objects.filter(user=request.user)
        books = Book.objects.filter(user=request.user)

        return redirect('pageturner:home') 
    else:
        print("create_bookshelf errors")
        print(form.errors)

    return render(request, template, {'form': form, "books": books, "bookshelves": bookshelves,'is_edit': False})


@never_cache 
def view_bookshelf(request, bookshelf_id, template="pageturner/view_bookshelf.html"):
    bookshelf = get_object_or_404(Bookshelf, id=bookshelf_id, user=request.user)
    print("Viewing Bookshelf:", bookshelf.name, bookshelf.id)
    books = Book.objects.filter(bookshelf=bookshelf)
    print("Books in this bookshelf:", books)
    return render(request, template, {"bookshelf": bookshelf, "books":books})

@never_cache 
def edit_bookshelf(request, bookshelf_id, template="pageturner/create_bookshelf_form.html"):
    bookshelf = get_object_or_404(Bookshelf, id=bookshelf_id, user=request.user)
    if request.method == 'POST':
        form = AddBookForm(request.POST, instance=bookshelf)
        if form.is_valid():
            form.save()
            return redirect('pageturner:view_bookshelf', bookshelf_id)
    else:
        form = AddBookForm(instance=bookshelf)

    return render(request, template, {'form': form, "bookshelf": bookshelf, 'is_edit': True})


@never_cache   
def delete_bookshelf(request, bookshelf_id):
    bookshelf = Bookshelf.objects.filter(id=bookshelf_id, user=request.user).delete()

    return redirect('pageturner:home') 

@never_cache
def add_book(request, template='pageturner/add_book_form.html'):
    print("request.user", request.user)
    form = AddBookForm(request.POST or None, user=request.user)
    books = Book.objects.filter(user=request.user).order_by('-created')
    
    if request.method == 'POST' and form.is_valid():
        book = form.save(commit=False)
        book.user = request.user
        book.save()
        return redirect('pageturner:home')
    else:
        print("POST data:", request.POST)
        print("add_book errors", form.errors)

    return render(request, template, {'form': form, "books": books, 'is_edit': False})

@never_cache 
def view_book(request, book_id, template="pageturner/view_book.html"):
    book = get_object_or_404(Book, id=book_id, user=request.user)
    print("book_id", book_id)
    return render(request, template, {"book": book})

@never_cache 
def edit_book(request, book_id, template="pageturner/add_book_form.html"):
    book = get_object_or_404(Book, id=book_id, user=request.user)
    if request.method == 'POST':
        form = AddBookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('pageturner:view_book', book_id)
    else:
        form = AddBookForm(instance=book)

    return render(request, template, {'form': form, "book": book, 'is_edit': True})

@never_cache 
def delete_book(request, book_id):
    book = Book.objects.filter(id=book_id, user=request.user).delete()

    return redirect('pageturner:home') 

@never_cache
def create_reading_challenge(request, template='pageturner/create_reading_challenge_form.html'):
    form = CreateReadingChallengeForm(request.POST, initial={'user': request.user}) 
    books = Book.objects.filter(user=request.user).order_by('-created')

    if request.method == 'POST' and form.is_valid():
        reading_challenge = form.save(commit=False) 
        reading_challenge.user = request.user 
        reading_challenge.save() 
        return redirect('pageturner:home') 
    else:
        print(form.errors) 


    return render(request, template, {'form': form, "books": books})

@never_cache   
def delete_book(request, book_id):
    book = Book.objects.filter(id=book_id, user=request.user).delete()

    return redirect('pageturner:home') 


@never_cache
def add_comment(request, book_id, template='pageturner/add_comment_form.html'):
    form = BookCommentForm(request.POST, initial={'user': request.user})  
    book = Book.objects.get(id=book_id, user=request.user)
    print("add_comment")
    if request.method == 'POST' and form.is_valid():
        print("add_comment valid")
        comment = form.save(commit=False) 
        comment.user = request.user
        comment.save() 

        book = Book.objects.get(id=book_id, user=request.user)

        return redirect('pageturner:view_book', book_id)
    else:
        print("create_bookshelf errors")
        print(form.errors)

    return render(request, template, {'form': form, "book": book, 'is_edit': False})
