from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("history", "0004_user_actor"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="listening",
            name="user",
        ),
        migrations.AlterField(
            model_name="listening",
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
