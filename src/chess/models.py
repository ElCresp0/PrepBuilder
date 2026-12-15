from django.db import models
from django.forms.models import ModelForm


class Collection(models.Model):
    title = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f'Collection "{self.title}" of {len(self.lines.all())} lines'


class ChessLine(models.Model):
    title = models.CharField(max_length=100, unique=True)
    pgn = models.CharField(max_length=2000)  # TODO: compress PGNs?
    collection = models.ForeignKey(
        Collection, on_delete=models.CASCADE, related_name="lines"
    )

class CollectionForm(ModelForm):
    class Meta:
        model = Collection
        fields = "__all__"

class ChessLineForm(ModelForm):
    class Meta:
        model = ChessLine
        fields = ["title", "pgn", "collection"]
