from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="contactmessage",
            name="phone_number",
            field=models.CharField(blank=True, max_length=20),
        ),
        migrations.AddField(
            model_name="contactmessage",
            name="subject",
            field=models.CharField(default="General Inquiry", max_length=150),
            preserve_default=False,
        ),
    ]
