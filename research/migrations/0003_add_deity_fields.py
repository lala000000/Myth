"""Add origin, image_url, description and created to Deity."""
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("research", "0002_creature"),
    ]

    operations = [
        migrations.AddField(
            model_name="deity",
            name="origin",
            field=models.CharField(max_length=200, blank=True, null=True, help_text="Optional origin/culture name"),
        ),
        migrations.AddField(
            model_name="deity",
            name="image_url",
            field=models.URLField(blank=True, null=True, help_text="Optional image URL for the deity"),
        ),
        migrations.AddField(
            model_name="deity",
            name="description",
            field=models.TextField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="deity",
            name="created",
            field=models.DateTimeField(auto_now_add=True, null=True),
        ),
    ]
