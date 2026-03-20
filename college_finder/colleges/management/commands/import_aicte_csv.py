import csv
from django.core.management.base import BaseCommand
from colleges.models import College, Course, CollegeCourse
from django.db import transaction


class Command(BaseCommand):
    help = "Import AICTE college & course data from CSV"

    BATCH_SIZE = 1000

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str)

    def handle(self, *args, **options):
        csv_file = options["csv_file"]

        self.stdout.write(self.style.SUCCESS("Starting AICTE CSV import..."))

        course_cache = {}
        college_course_buffer = []

        with open(csv_file, encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            college_buffer = []
            aicte_ids_in_batch = set()

            for row in reader:

                # ---------- NORMALIZE ----------
                aicte_id = row["AICTE ID"].strip()
                institute_name = row["Institute Name"].strip()
                address = row["Address"].strip()
                district = row["District"].strip()
                state = row["State"].strip()
                institution_type = row["Institution Type"].strip()
                university = row["University"].strip()

                is_women = row["Women"].strip().upper() == "YES"
                is_minority = row["Minority"].strip().upper() == "YES"

                programme = row["Programme"].strip()
                level = row["Level of the course"].strip()
                course_name = row["Course"].strip()
                course_type = row["Course Type"].strip()

                intake = int(row["Intake"] or 0)
                enrolment = int(row["Enrollment"] or 0)
                placement = row.get("Placement", "").strip()

                # ---------- COLLEGE BUFFER ----------
                if aicte_id not in aicte_ids_in_batch:
                    college_buffer.append(
                        College(
                            aicte_id=aicte_id,
                            name=institute_name,
                            address=address,
                            district=district,
                            state=state,
                            institution_type=institution_type,
                            university=university,
                            is_women=is_women,
                            is_minority=is_minority,
                        )
                    )
                    aicte_ids_in_batch.add(aicte_id)

                # ---------- COURSE (CACHE) ----------
                course_key = (course_name, programme, level)
                if course_key not in course_cache:
                    course, _ = Course.objects.get_or_create(
                        name=course_name,
                        programme=programme,
                        level=level,
                    )
                    course_cache[course_key] = course

                # TEMP store college-course data
                college_course_buffer.append({
                    "aicte_id": aicte_id,
                    "course": course_cache[course_key],
                    "course_type": course_type,
                    "intake": intake,
                    "enrolment": enrolment,
                    "placement": placement,
                })

                # ---------- BATCH FLUSH ----------
                if len(college_buffer) >= self.BATCH_SIZE:
                    self.flush_batch(college_buffer, college_course_buffer)
                    college_buffer.clear()
                    college_course_buffer.clear()
                    aicte_ids_in_batch.clear()

            # ---------- FINAL FLUSH ----------
            if college_buffer:
                self.flush_batch(college_buffer, college_course_buffer)

        self.stdout.write(self.style.SUCCESS("Import completed successfully."))

    @transaction.atomic
    def flush_batch(self, college_buffer, college_course_buffer):
        # 1️⃣ Save colleges
        College.objects.bulk_create(
            college_buffer,
            ignore_conflicts=True
        )

        # 2️⃣ Fetch saved colleges
        saved_colleges = {
            c.aicte_id: c
            for c in College.objects.filter(
                aicte_id__in=[c.aicte_id for c in college_buffer]
            )
        }

        # 3️⃣ Build CollegeCourse objects
        cc_objects = []
        for item in college_course_buffer:
            college = saved_colleges.get(item["aicte_id"])
            if not college:
                continue

            cc_objects.append(
                CollegeCourse(
                    college=college,
                    course=item["course"],
                    course_type=item["course_type"],
                    intake=item["intake"],
                    enrolment=item["enrolment"],
                    placement=item["placement"],
                )
            )

        # 4️⃣ Save college-course relations
        CollegeCourse.objects.bulk_create(
            cc_objects,
            ignore_conflicts=True
        )
