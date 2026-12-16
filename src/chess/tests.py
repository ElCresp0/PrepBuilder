from django.test import TestCase

from .models import ChessLine, Collection


class LineModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        """
        sets up read-only data once for the whole class (hence the class method with cls instead of self)
        """
        cls.collection = Collection.objects.create(title="coll1")
        cls.line1 = ChessLine.objects.create(
            title="line1", pgn="TODO: validate pgn", collection=cls.collection
        )

    def setUp(self):
        """
        sets up data before each method
        """
        self.collection2 = Collection.objects.create(title="coll2")
        self.line2 = ChessLine.objects.create(
            title="TODO: allow lines with same title in different collections",
            pgn="TODO: validate pgn",
            collection=self.collection2,
        )
        self.line3 = ChessLine.objects.create(
            title="line3",
            pgn="dummy PGN",
            collection=self.collection2,
        )

    def test_line_deleted_alongside_collection(self):
        """
        deleting a collection should result in all its linen being deleted
        """
        pk_line_to_be_deleted = self.line2.pk

        self.assertTrue(ChessLine.objects.filter(pk=pk_line_to_be_deleted).exists())
        
        collection = Collection.objects.get(pk=self.collection2.pk)
        collection.delete()

        self.assertFalse(ChessLine.objects.filter(pk=pk_line_to_be_deleted).exists())
