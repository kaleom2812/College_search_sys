from rest_framework import serializers
from .models import College, Course, CollegeCourse


# -------------------------
# Course Serializer
# -------------------------
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            "id",
            "name",
            "programme",
            "level",
        ]


# -------------------------
# CollegeCourse Serializer
# -------------------------
class CollegeCourseSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = CollegeCourse
        fields = [
            "id",
            "course",
            "course_type",
            "intake",
            "enrolment",
            "placement",
        ]


# -------------------------
# College Serializer
# -------------------------
class CollegeSerializer(serializers.ModelSerializer):
    courses = CollegeCourseSerializer(
        source="college_courses",
        many=True,
        read_only=True
    )

    class Meta:
        model = College
        fields = [
            "id",
            "aicte_id",
            "name",
            "address",
            "district",
            "state",
            "institution_type",
            "university",
            "is_women",
            "is_minority",
            "last_verified",
            "courses",
        ]
