import django_filters
from .models import College


class CollegeFilter(django_filters.FilterSet):

    institution_type = django_filters.CharFilter(
        field_name="institution_type",
        lookup_expr="icontains"
    )

    state = django_filters.CharFilter(
        field_name="state",
        lookup_expr="icontains"
    )

    district = django_filters.CharFilter(
        field_name="district",
        lookup_expr="icontains"
    )

    programme = django_filters.CharFilter(
        field_name="college_courses__course__programme",
        lookup_expr="exact"
    )

    level = django_filters.CharFilter(
        field_name="college_courses__course__level",
        lookup_expr="exact"
    )

    course = django_filters.CharFilter(
        field_name="college_courses__course__name",
        lookup_expr="icontains"
    )

    class Meta:
        model = College
        fields = [
            "institution_type",
            "state",
            "district",
            "programme",
            "level",
            "course",
        ]