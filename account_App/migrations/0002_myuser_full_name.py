from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("account_App", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="myuser",
            name="full_name",
            field=models.CharField(
                blank=True,
                max_length=150,
                verbose_name="نام و نام خانوادگی",
            ),
        ),
    ]
