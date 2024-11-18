from django.db import migrations, models

import django.db.models.deletion


def get_user_actor(apps, schema_editor):
    MyModel = apps.get_model("favorites", "TrackFavorite")
    for row in MyModel.objects.all():
        actor = row.user.actor
        row.actor = actor
        row.save(update_fields=["actor"])


class Migration(migrations.Migration):
    dependencies = [
        ("favorites", "0003_trackfavorite_actor_trackfavorite_fid_and_more"),
    ]

    operations = [
        migrations.RunPython(get_user_actor, reverse_code=migrations.RunPython.noop),
    ]
