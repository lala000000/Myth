"""Add domains field to Deity model."""
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("research", "0003_add_deity_fields"),
    ]

    operations = [
        migrations.AddField(
            model_name="deity",
            name="domains",
            field=models.TextField(blank=True, null=True),
        ),
    ]
