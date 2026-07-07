
from django.urls import path,include
from .views import  BookListAPIView,BookDetailAPIView



urlpatterns = [
    path('book/',BookListAPIView.as_view(),name='books'),
    path('book/<int:pk>',BookListAPIView.as_view(),name='books'),
    path('books/<pk>/',BookDetailAPIView.as_view(),name='books'),

]
