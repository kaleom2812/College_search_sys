from django.db.models import Q

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from django_filters.rest_framework import DjangoFilterBackend

from .models import College, Course
from .serializers import CollegeSerializer, CourseSerializer
from .filters import CollegeFilter




class CollegeListAPIView(generics.ListAPIView):
    queryset = College.objects.all().distinct()
    serializer_class = CollegeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = CollegeFilter

    def get_queryset(self):
        queryset = College.objects.all().distinct()
        params = self.request.query_params

        college_name = params.get("college_name")
        course_keyword = params.get("course")

        # OR-based search (college name OR course keyword)
        if college_name or course_keyword:
            q = Q()

            if college_name:
                q |= Q(name__icontains=college_name)

            if course_keyword:
                q |= Q(
                    college_courses__course__name__icontains=course_keyword
                )

            queryset = queryset.filter(q)

        return queryset


class CollegeDetailAPIView(generics.RetrieveAPIView):
    queryset = College.objects.all()
    serializer_class = CollegeSerializer
    lookup_field = 'id'

class CourseListAPIView(generics.ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



class CompareCollegesAPIView(APIView):
    def get(self, request):
        ids = request.query_params.get('ids')

        if not ids:
            return Response(
                {"error": "Please provide college IDs using ?ids=1,2"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            id_list = [int(i) for i in ids.split(',')]
        except ValueError:
            return Response(
                {"error": "College IDs must be integers"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if len(id_list) < 2:
            return Response(
                {"error": "At least two colleges are required for comparison"},
                status=status.HTTP_400_BAD_REQUEST
            )

        colleges = College.objects.filter(id__in=id_list).distinct()

        if colleges.count() < len(id_list):
            return Response(
                {"error": "One or more colleges not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CollegeSerializer(colleges, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



