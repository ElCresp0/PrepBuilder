from django.shortcuts import get_object_or_404, redirect, render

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
    line = get_object_or_404(ChessLine, pk=line_id)

    if request.method == "POST" and request.POST.get("_action", "") == "DELETE":
        line.delete()
        return redirect("chess:index")

    return render(
        request=request,
        template_name="chess/construct.html",
        context={"line": line}
    )