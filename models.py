from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


    
class Bookshelf(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    background_color = models.CharField(max_length=7, default='#ffffff')

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'pageturner_bookshelf' 

    def __str__(self):
        return self.name

class Book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    description = models.CharField(max_length=500, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)
    bookshelf = models.ForeignKey(Bookshelf, blank=True, null=True, on_delete=models.PROTECT)
    genre = models.CharField(max_length=100, blank=True, null=True)
    background_color = models.CharField(max_length=7, default='#ffffff')

    date_started = models.DateTimeField(blank=True, null=True)
    date_finished = models.DateTimeField(blank=True, null=True)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'pageturner_book'

    def __str__(self):
        return self.title
    
    @staticmethod
    def total_books_read_by_user(user):
        return Book.objects.filter(user=user, date_finished__isnull=False).count()

    @staticmethod
    def books_read_dates(user):
        return Book.objects.filter(user=user, date_finished__isnull=False).values('title', 'date_finished')

class ReadingChallenge(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    goal_number = models.PositiveIntegerField()
    description = models.CharField(max_length=500)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    
    class Meta:
        db_table = 'pageturner_reading_goal'

    def __str__(self):
        return self.title
    

    @property
    def is_active(self):
        now = timezone.now()
        return self.start_date <= now <= self.end_date
    
    def books_read_in_challenge(self):
        return Book.objects.filter(
            user=self.user,
            date_finished__gte=self.start_date,
            date_finished__lte=self.end_date
        ).count()
    
    @property
    def progress_percentage(self):
        books_read = self.books_read_in_challenge()
        if self.goal_number > 0:
            return (books_read / self.goal_number) * 100
        return 0 
    

class BookComment(models.Model):
    comment = models.CharField(max_length=5000)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comment')
    class Meta:
        db_table = 'pageturner_book_comment' 

    def __str__(self):
        return self.name
    

class BookReview(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveIntegerField(choices=[(1, '1 Star'), (2, '2 Stars'), (3, '3 Stars'), (4, '4 Stars'), (5, '5 Stars')])
    review_text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'pageturner_book_review'

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'pageturner_tag'

    def __str__(self):
        return self.name

class BookTag(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='book_tags')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

    class Meta:
        db_table = 'pageturner_book_tag'