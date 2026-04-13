from django.urls import includes, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from . import views
from django.shortcuts import redirect
from django.conf import settings
from django.contrib import admin

app_name = "polls" 

urlpatterns = [
     path('admin/', admin.site.urls),
    path("polls/", include("django_polls.polls.urls")),
    path("", lambda request: redirect("polls/")),
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema")),
]
if not settings.TESTING:
    from debug_toolbar.toolbar import debug_toolbar_urls
    urlpatterns += debug_toolbar_urls()