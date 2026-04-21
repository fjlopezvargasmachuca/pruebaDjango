from rest_framework import serializers
from .models import Question, Choice
from django.contrib.auth.models import User

class QuestionSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Question
        fields = ["url", "question_text", "pub_date"]

class ChoiceSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Choice
        fields = ["url", "choice_text", "votes", "question"]