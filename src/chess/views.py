from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .models import ChessLine, ChessLineForm, CollectionForm


def index(request):
    return render(
        request=request,
        template_name="chess/index.html",
        context={"lines": ChessLine.objects.all()}
    )

def new_line(request):
    if request.method ==  "POST":
        if request.POST.get("pgn", ""):
            form = ChessLineForm(request.POST)
            if form.is_valid():
                line = form.save()
                return redirect("chess:lines", line.id)
        else:
            form = CollectionForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect("chess:new_line")

    else:
        chess_line_form = ChessLineForm()
        collection_form = CollectionForm()

    return render(
        request=request,
        template_name="chess/lines.html",
        context={"chess_line_form": chess_line_form, "collection_form": collection_form}
    )

def lines(request, line_id):
    line = get_object_or_404(ChessLine, pk=line_id)

    return render(
        request=request,
        template_name="chess/lines.html",
        context={"line": line}
    )

def delete_line(request, line_id):
    line = get_object_or_404(ChessLine, pk=line_id)

    if request.method == "POST":
        line.delete()
        return redirect("chess:index")

    raise Http404("delete_line called with wrong request method")
