from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0011_scheduleoverride_school_hs_to_us'),
    ]

    operations = [
        migrations.AlterField(
            model_name='scheduleoverride',
            name='schedule',
            field=models.CharField(choices=[('all', 'Normal MTF'), ('wed', 'Normal Wednesday'), ('thurs', 'Normal Thursday'), ('early', 'Early Dismissal'), ('amass', 'AM Assembly'), ('pmass', 'PM Assembly'), ('A', 'A Schedule'), ('B', 'B Schedule'), ('C', 'C Schedule'), ('D', 'D Schedule'), ('E', 'E Schedule'), ('F', 'F Schedule'), ('G', 'G Schedule'), ('H', 'H Schedule'), ('ms_exams', 'MS Exams'), ('us_exams', 'US Exams'), ('special', 'Other')], max_length=20),
        ),
    ]
