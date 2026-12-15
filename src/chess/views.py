from django.http import Http404
from django.shortcuts import render

from .models import ChessLine


def index(request):
    return render(
        request=request,
        template_name="chess/index.html",
        context={"lines": ChessLine.objects.all()}
    )

def construct_new(request):
    return render(
        request=request,
        template_name="chess/construct.html"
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