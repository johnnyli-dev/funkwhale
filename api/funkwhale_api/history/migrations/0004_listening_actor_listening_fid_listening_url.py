import uuid
from django.db import migrations, models
from django.urls import reverse

from funkwhale_api.federation import utils
import django.db.models.deletion


def gen_uuid(apps, schema_editor):
    MyModel = apps.get_model("history", "Listening")
    for row in MyModel.objects.all():
        row.uuid = uuid.uuid4()
        row.fid = utils.full_url(
            reverse("history:listenings-detail", kwargs={"uuid": row.uuid})
        )
        row.save(update_fields=["uuid", "fid"])


class Migration(migrations.Migration):
    dependencies = [
        ("history", "0003_listening_source"),
        ("federation", "0028_auto_20221027_1141"),
    ]

    operations = [
        migrations.AddField(
            model_name="listening",
            name="actor",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="listenings",
                to="federation.actor",
            ),
        ),
        migrations.AddField(
            model_name="listening",
            name="fid",
            field=models.URLField(
                max_length=500,
                null=True,
            ),
        ),
        migrations.AddField(
            model_name="listening",
            name="url",
            field=models.URLField(blank=True, max_length=500, null=True),
        ),
        migrations.AddField(
            model_name="listening",
            name="uuid",
            field=models.UUIDField(default=uuid.uuid4, null=True),
        ),
        migrations.RunPython(gen_uuid, reverse_code=migrations.RunPython.noop),
        migrations.AlterField(
            model_name="listening",
            name="uuid",
            field=models.UUIDField(unique=True),
        ),
        migrations.AlterField(
            model_name="listening",
            name="fid",
            field=models.URLField(
                unique=True,
                db_index=True,
            ),
        ),
    ]
