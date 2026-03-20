from django.urls import path
from .views import (
    CollegeListAPIView,
    CollegeDetailAPIView,
    CompareCollegesAPIView
)

urlpatterns = [
    path("colleges/", CollegeListAPIView.as_view(), name="college-list"),
    path("colleges/<int:id>/", CollegeDetailAPIView.as_view(), name="college-detail"),
    path("compare/", CompareCollegesAPIView.as_view(), name="compare-colleges"),
]
