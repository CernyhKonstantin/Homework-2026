from django.core.management.base import BaseCommand
from api.models import Poem


POEMS = [
    {
        "title": "The Road Not Taken",
        "author": "Robert Frost",
        "theme": "life",
        "text": "Two roads diverged in a yellow wood,\nAnd sorry I could not travel both\nAnd be one traveler, long I stood\nAnd looked down one as far as I could\nTo where it bent in the undergrowth.",
    },
    {
        "title": "Hope Is the Thing with Feathers",
        "author": "Emily Dickinson",
        "theme": "hope",
        "text": "Hope is the thing with feathers\nThat perches in the soul,\nAnd sings the tune without the words,\nAnd never stops at all.",
    },
    {
        "title": "A Red, Red Rose",
        "author": "Robert Burns",
        "theme": "love",
        "text": "O my Luve is like a red, red rose\nThat's newly sprung in June;\nO my Luve is like the melody\nThat's sweetly played in tune.",
    },
    {
        "title": "Dreams",
        "author": "Langston Hughes",
        "theme": "dreams",
        "text": "Hold fast to dreams\nFor if dreams die\nLife is a broken-winged bird\nThat cannot fly.",
    },
    {
        "title": "I Wandered Lonely as a Cloud",
        "author": "William Wordsworth",
        "theme": "nature",
        "text": "I wandered lonely as a cloud\nThat floats on high o'er vales and hills,\nWhen all at once I saw a crowd,\nA host, of golden daffodils.",
    },
    {
        "title": "Love's Philosophy",
        "author": "Percy Bysshe Shelley",
        "theme": "love",
        "text": "The fountains mingle with the river\nAnd the rivers with the ocean,\nThe winds of heaven mix for ever\nWith a sweet emotion.",
    },
    {
        "title": "Life",
        "author": "Charlotte Brontë",
        "theme": "life",
        "text": "Life, believe, is not a dream\nSo dark as sages say;\nOft a little morning rain\nForetells a pleasant day.",
    },
    {
        "title": "A Psalm of Life",
        "author": "Henry Wadsworth Longfellow",
        "theme": "life",
        "text": "Tell me not, in mournful numbers,\nLife is but an empty dream!\nFor the soul is dead that slumbers,\nAnd things are not what they seem.",
    },
]


class Command(BaseCommand):
    help = "Load the example poem collection into the database."

    def handle(self, *args, **options):
        created_count = 0
        for poem_data in POEMS:
            _, created = Poem.objects.update_or_create(
                title=poem_data["title"],
                author=poem_data["author"],
                defaults=poem_data,
            )
            created_count += int(created)
        self.stdout.write(self.style.SUCCESS(
            f"Poem collection loaded. {created_count} new poem(s) added; {len(POEMS)} available."
        ))
