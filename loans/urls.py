from django.urls import path

from loans.views import AssessView, StatsView

urlpatterns = [
    path("assess/", AssessView.as_view()),
    path("stats/", StatsView.as_view()),
]
