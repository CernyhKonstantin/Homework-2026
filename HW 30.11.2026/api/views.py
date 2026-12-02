from django.db.models import Q
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Poem
from .serializers import PoemSerializer
from .services import FORTUNES, generate_number_set, generate_random_number, get_random_fortune


@api_view(["GET"])
def api_root(request):
    return Response({
        "message": "Welcome to the Homework 30.11.2026 REST API.",
        "endpoints": {
            "fortune": "/api/fortune/",
            "fortune_list": "/api/fortunes/",
            "random_number": "/api/numbers/random/",
            "number_in_range": "/api/numbers/range/?min=1&max=10",
            "number_set": "/api/numbers/set/?count=5&min=1&max=50",
            "random_poem": "/api/poems/random/",
            "random_poem_by_author": "/api/poems/random/?author=Robert Frost",
            "random_poem_by_theme": "/api/poems/random/?theme=life",
            "poem_titles_by_author": "/api/poems/titles/?author=Robert Frost",
            "authors": "/api/poems/authors/",
            "themes": "/api/poems/themes/",
            "poem_titles_by_theme": "/api/poems/titles/?theme=love",
            "all_poems": "/api/poems/",
        },
    })


@api_view(["GET"])
def fortune(request):
    return Response({"fortune": get_random_fortune()})


@api_view(["GET"])
def fortune_list(request):
    return Response({"fortunes": FORTUNES})


def parse_integer(value, field_name, default=None):
    if value is None:
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        raise ValueError(f"'{field_name}' must be an integer.")


@api_view(["GET"])
def random_number(request):
    value = generate_random_number()
    return Response({"number": value})


@api_view(["GET"])
def number_in_range(request):
    try:
        minimum = parse_integer(request.query_params.get("min"), "min", 0)
        maximum = parse_integer(request.query_params.get("max"), "max", 100)
        if minimum > maximum:
            return Response({"error": "'min' must be less than or equal to 'max'."},
                            status=status.HTTP_400_BAD_REQUEST)
        return Response({"number": generate_random_number(minimum, maximum),
                         "min": minimum, "max": maximum})
    except ValueError as error:
        return Response({"error": str(error)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def number_set(request):
    try:
        count = parse_integer(request.query_params.get("count"), "count", 5)
        minimum = parse_integer(request.query_params.get("min"), "min", 0)
        maximum = parse_integer(request.query_params.get("max"), "max", 100)
        unique_value = request.query_params.get("unique", "false").lower()
        if count < 1 or count > 1000:
            return Response({"error": "'count' must be between 1 and 1000."},
                            status=status.HTTP_400_BAD_REQUEST)
        if minimum > maximum:
            return Response({"error": "'min' must be less than or equal to 'max'."},
                            status=status.HTTP_400_BAD_REQUEST)
        if unique_value not in ("true", "false"):
            return Response({"error": "'unique' must be true or false."},
                            status=status.HTTP_400_BAD_REQUEST)
        unique = unique_value == "true"
        numbers = generate_number_set(count, minimum, maximum, unique)
        return Response({"numbers": numbers, "count": len(numbers), "min": minimum,
                         "max": maximum, "unique": unique})
    except ValueError as error:
        return Response({"error": str(error)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def poem_list(request):
    poems = Poem.objects.all()
    author = request.query_params.get("author")
    theme = request.query_params.get("theme")
    if author:
        poems = poems.filter(author__iexact=author)
    if theme:
        poems = poems.filter(theme__iexact=theme)
    return Response(PoemSerializer(poems, many=True).data)


@api_view(["GET"])
def random_poem(request):
    poems = Poem.objects.all()
    author = request.query_params.get("author")
    theme = request.query_params.get("theme")
    if author:
        poems = poems.filter(author__iexact=author)
    if theme:
        poems = poems.filter(theme__iexact=theme)
    poem = poems.order_by("?").first()
    if poem is None:
        return Response({"error": "No poem matches the requested filters."},
                        status=status.HTTP_404_NOT_FOUND)
    return Response(PoemSerializer(poem).data)


@api_view(["GET"])
def authors(request):
    values = Poem.objects.order_by("author").values_list("author", flat=True).distinct()
    return Response({"authors": list(values)})


@api_view(["GET"])
def themes(request):
    values = Poem.objects.order_by("theme").values_list("theme", flat=True).distinct()
    return Response({"themes": list(values)})


@api_view(["GET"])
def poem_titles(request):
    poems = Poem.objects.all()
    author = request.query_params.get("author")
    theme = request.query_params.get("theme")
    if not author and not theme:
        return Response({"error": "Provide an 'author' or 'theme' query parameter."},
                        status=status.HTTP_400_BAD_REQUEST)
    if author:
        poems = poems.filter(author__iexact=author)
    if theme:
        poems = poems.filter(theme__iexact=theme)
    return Response({
        "titles": list(poems.order_by("title").values_list("title", flat=True)),
        "author": author,
        "theme": theme,
    })
