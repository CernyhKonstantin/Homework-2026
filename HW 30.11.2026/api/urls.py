from django.urls import path
from . import views

urlpatterns = [
    path("", views.api_root, name="api-root"),
    path("fortune/", views.fortune, name="fortune"),
    path("fortunes/", views.fortune_list, name="fortune-list"),
    path("numbers/random/", views.random_number, name="random-number"),
    path("numbers/range/", views.number_in_range, name="number-in-range"),
    path("numbers/set/", views.number_set, name="number-set"),
    path("poems/", views.poem_list, name="poem-list"),
    path("poems/random/", views.random_poem, name="random-poem"),
    path("poems/authors/", views.authors, name="authors"),
    path("poems/themes/", views.themes, name="themes"),
    path("poems/titles/", views.poem_titles, name="poem-titles"),
]
