"""Create Creature model."""
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = False

    dependencies = [
        ("research", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Creature",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=200)),
                ("origin", models.CharField(blank=True, help_text="Culture or origin (e.g. Greek)", max_length=200)),
                ("image_url", models.URLField(blank=True, help_text="URL to an image of the creature")),
                ("description", models.TextField(blank=True)),
                ("created", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["-created"],
            },
        ),
    ]
