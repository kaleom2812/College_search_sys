from django.db import models

# Create your models here.
from django.db import models


class College(models.Model):
    
    name = models.CharField(max_length=255, db_index=True)
    state = models.CharField(max_length=100, db_index=True)
    district = models.CharField(max_length=100, db_index=True)
    institution_type = models.CharField(max_length=100, db_index=True)
    programme = models.CharField(max_length=100, db_index=True)


    INSTITUTION_TYPE_CHOICES = [
        ('PRIVATE-SELF FINANCING', 'Private Self Financing'),
        ('GOVERNMENT', 'Government'),
        ('GOVT AIDED', 'Government Aided'),
        ('DEEMED PVT', 'Deemed to be University (Private)'),
        ('DEEMED GOVT', 'Deemed to be University (Government)'),
        ('STATE GOVT UNIVERSITY', 'State Government University'),
        ('STATE PRIVATE UNIVERSITY', 'State Private University'),
        ('CENTRAL UNIVERSITY', 'Central University'),
    ]

    # --- Core identity ---
    aicte_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)

    # --- Location ---
    address = models.TextField(blank=True, null=True)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    # --- Classification ---
    institution_type = models.CharField(
        max_length=50,
        choices=INSTITUTION_TYPE_CHOICES
    )

    university = models.CharField(max_length=255, blank=True, null=True)

    # --- Special flags ---
    is_women = models.BooleanField(default=False)
    is_minority = models.BooleanField(default=False)

    # --- Metadata ---
    last_verified = models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.state})"

class Course(models.Model):

    LEVEL_CHOICES = [
        ('UNDER GRADUATE', 'Under Graduate'),
        ('DIPLOMA', 'Diploma'),
        ('POST GRADUATE', 'Post Graduate'),
        ('POST GRADUATE DIPLOMA', 'Post Graduate Diploma'),
        ('POST DIPLOMA', 'Post Diploma'),
        ('POST GRADUATE CERTIFICATE', 'Post Graduate Certificate'),
        ('INTEGRATED', 'Integrated'),
        ('FELLOWSHIP', 'Fellowship'),
    ]

    PROGRAMME_CHOICES = [
        ('ENGINEERING AND TECHNOLOGY', 'Engineering and Technology'),
        ('MANAGEMENT', 'Management'),
        ('COMPUTER APPLICATIONS', 'Computer Applications'),
        ('APPLIED ARTS AND CRAFTS', 'Applied Arts and Crafts'),
        ('DESIGN', 'Design'),
        ('HOTEL MANAGEMENT AND CATERING', 'Hotel Management and Catering'),
        ('PLANNING', 'Planning'),
        ('AI & DATA SCIENCE', 'AI & Data Science'),
        ('LOGISTICS', 'Logistics'),
        ('NO DATA', 'No Data Available'),
    ]

    name = models.CharField(max_length=255)
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    programme = models.CharField(max_length=50, choices=PROGRAMME_CHOICES)

    def __str__(self):
        return f"{self.name} ({self.level})"

class CollegeCourse(models.Model):

    COURSE_TYPE_CHOICES = [
        ('REGULAR', 'Regular'),
        ('PART TIME', 'Part Time'),
        ('DISTANCE', 'Distance'),
        ('OTHER', 'Other'),
    ]

    college = models.ForeignKey(
        College,
        on_delete=models.CASCADE,
        related_name='college_courses'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='college_courses'
    )

    course_type = models.CharField(
        max_length=20,
        choices=COURSE_TYPE_CHOICES,
        blank=True,
        null=True
    )

    intake = models.PositiveIntegerField(default=0)
    enrolment = models.PositiveIntegerField(default=0)
    placement = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.college.name} - {self.course.name}"


