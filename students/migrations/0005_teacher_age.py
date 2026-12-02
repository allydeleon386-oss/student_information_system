from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("students", "0004_student_year_level")]

    operations = [
        migrations.AddField(
            model_name="teacher",
            name="age",
            field=models.PositiveSmallIntegerField(blank=True, null=True),
        ),
    ]
