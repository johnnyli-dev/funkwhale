from django.db import migrations, models
import django.db.models.deletion


def get_user_actor(apps, schema_editor):
    MyModel = apps.get_model("history", "Listening")
    for row in MyModel.objects.all():
        actor = row.user.actor
        row.actor = actor
        row.save(update_fields=["actor"])


class Migration(migrations.Migration):
    dependencies = [
        ("history", "0004_listening_actor_listening_fid_listening_url"),
        ("federation", "0028_auto_20221027_1141"),
    ]

    operations = [
        migrations.AlterField(
            model_name="listening",
            name="fid",
            field=models.URLField(
                unique=True,
                db_index=True,
                max_length=500,
            ),
        ),
        migrations.RunPython(get_user_actor, reverse_code=migrations.RunPython.noop),
    ]
