from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("students", "0003_people_crud")]

    operations = [
        migrations.AddField(
            model_name="student",
            name="year_level",
            field=models.PositiveSmallIntegerField(
                blank=True,
                choices=[(1, "1st Year"), (2, "2nd Year"), (3, "3rd Year"), (4, "4th Year")],
                null=True,
            ),
        ),
    ]
