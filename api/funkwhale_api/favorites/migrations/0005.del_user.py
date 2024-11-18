from django.db import migrations, models

import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("favorites", "0004_user_actor"),
    ]

    operations = [
        migrations.AlterUniqueTogether(
            name="trackfavorite",
            unique_together={("track", "actor")},
        ),
        migrations.RemoveField(
            model_name="trackfavorite",
            name="user",
        ),
        migrations.AlterField(
            model_name="trackfavorite",
            name="actor",
            field=models.ForeignKey(
                blank=False,
                null=False,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="track_favorites",
                to="federation.actor",
            ),
        ),
    ]
