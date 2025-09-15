
from django.urls import path
from . import views

app_name = 'pageturner'

urlpatterns = [
    path('home/', views.home, name='home'),
    path('register/',  views.register, name='register'),
    path('login/',  views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('add/book/', views.add_book, name='add_book'),
    path('view/book/<int:book_id>', views.view_book, name='view_book'),
    path('edit/book/<int:book_id>', views.edit_book, name='edit_book'),
    path('delete/book/<int:book_id>', views.delete_book, name='delete_book'),
    path('create/bookshelf/', views.create_bookshelf, name='create_bookshelf'),
    path('view/bookshelf/<int:bookshelf_id>', views.view_bookshelf, name='view_bookshelf'),
    path('edit/bookshelf/<int:bookshelf_id>', views.edit_bookshelf, name='edit_bookshelf'),
    path('delete/bookshelf/<int:bookshelf_id>', views.delete_bookshelf, name='delete_bookshelf'),
    path('create/reading/challenge', views.create_reading_challenge, name='create_reading_challenge'),
    path('add/comment/<int:book_id>', views.add_comment, name='add_comment'),
]
