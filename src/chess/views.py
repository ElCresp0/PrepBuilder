from django.http import Http404
from django.shortcuts import redirect, render

from .models import ChessLine, ChessLineForm, CollectionForm


def index(request):
    return render(
        request=request,
        template_name="chess/index.html",
        context={"lines": ChessLine.objects.all()}
    )

def construct_new(request):
    if request.method ==  "POST":
        if request.POST.get("pgn", ""):
            form = ChessLineForm(request.POST)
            if form.is_valid():
                line = form.save()
                return redirect("chess:construct", line.id)
        else:
            form = CollectionForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect("chess:construct_new")

    else:
        chess_line_form = ChessLineForm()
        collection_form = CollectionForm()

    return render(
        request=request,
        template_name="chess/construct.html",
        context={"chess_line_form": chess_line_form, "collection_form": collection_form}
    )

def construct(request, line_id):
    try:
        line = ChessLine.objects.get(pk=line_id)
    except ChessLine.DoesNotExist:
        raise Http404("Requested line doesn't exist")

    return render(
        request=request,
        template_name="chess/construct.html",
        context={"line": line}
    )