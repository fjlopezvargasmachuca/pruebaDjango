from django.shortcuts import get_object_or_404, render
from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.template import loader
from .models import Choice, Question
from django.views import generic
from django.utils import timezone
from .decorators import log_to_file, login_required
from django.utils.decorators import method_decorator


@method_decorator(log_to_file, name='dispatch')
class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        return Question.objects.filter(
            pub_date__lte=timezone.now()
        ).order_by("-pub_date")[:5]

class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

    def get_queryset(self):
        from django.utils import timezone
        return Question.objects.filter(pub_date__lte=timezone.now())


class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"
    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())
    
@login_required
@log_to_file
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)

    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "No has seleccionado una opción.",
            },
        )

    if Choice.objects.filter(question=question, voters=request.user).exists():
        return HttpResponse("Ya has votado en esta pregunta")

    selected_choice.voters.add(request.user)

    selected_choice.votes = F("votes") + 1
    selected_choice.save()

    return HttpResponseRedirect(
        reverse("polls:results", args=(question.id,))
    )