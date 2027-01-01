from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("guide", "0027_ueber_mich_franzoesisch"),
    ]

    operations = [
        migrations.DeleteModel(name="VisitCounter"),
    ]
