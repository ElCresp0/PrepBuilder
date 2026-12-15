from django.db import models


class Collection(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return f'Collection "{self.title}" of {len(self.lines.all())} lines'


class ChessLine(models.Model):
    title = models.CharField(max_length=100)
    pgn = models.CharField(max_length=2000)  # TODO: compress PGNs?
    collection = models.ForeignKey(
        Collection, on_delete=models.CASCADE, related_name="lines"
    )
