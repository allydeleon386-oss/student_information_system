from datetime import date

from django.db import migrations, models
import django.core.validators


def split_names_and_assign_codes(apps, schema_editor):
    Student = apps.get_model("students", "Student")
    year = date.today().strftime("%y")
    for number, student in enumerate(Student.objects.order_by("pk").iterator(), start=1):
        parts = (student.name or "").split()
        student.first_name = parts[0] if parts else None
        student.last_name = parts[-1] if len(parts) > 1 else None
        student.middle_name = " ".join(parts[1:-1]) or None
        student.record_code = f"{year}-SC-{number:04d}"
        student.save(update_fields=["first_name", "middle_name", "last_name", "record_code"])


class Migration(migrations.Migration):
    dependencies = [("students", "0002_student_address")]

    operations = [
        migrations.AddField("student", "first_name", models.CharField(blank=True, max_length=80, null=True, validators=[django.core.validators.MinLengthValidator(2)])),
        migrations.AddField("student", "middle_name", models.CharField(blank=True, max_length=80, null=True)),
        migrations.AddField("student", "last_name", models.CharField(blank=True, max_length=80, null=True, validators=[django.core.validators.MinLengthValidator(3)])),
        migrations.AddField("student", "record_code", models.CharField(blank=True, max_length=20, null=True)),
        migrations.RunPython(split_names_and_assign_codes, migrations.RunPython.noop),
        migrations.AlterField("student", "record_code", models.CharField(blank=True, max_length=20, unique=True)),
        migrations.AlterField("student", "email", models.EmailField(max_length=254, unique=True)),
        migrations.RemoveField("student", "name"),
        migrations.CreateModel(
            name="Teacher",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("first_name", models.CharField(blank=True, max_length=80, null=True, validators=[django.core.validators.MinLengthValidator(2)])),
                ("middle_name", models.CharField(blank=True, max_length=80, null=True)),
                ("last_name", models.CharField(blank=True, max_length=80, null=True, validators=[django.core.validators.MinLengthValidator(3)])),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("address", models.CharField(blank=True, max_length=255)),
                ("record_code", models.CharField(blank=True, max_length=20, unique=True)),
                ("subject", models.CharField(max_length=100)),
            ],
            options={"ordering": ["id"]},
        ),
    ]
