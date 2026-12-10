from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0012_scheduleoverride_exam_schedules'),
    ]

    operations = [
        migrations.AlterField(
            model_name='scheduleoverride',
            name='schedule',
            field=models.CharField(choices=[('all', 'Normal MTF'), ('wed', 'Normal Wednesday'), ('thurs', 'Normal Thursday'), ('early', 'Early Dismissal'), ('amass', 'AM Assembly'), ('pmass', 'PM Assembly'), ('A', 'A Schedule'), ('B', 'B Schedule'), ('C', 'C Schedule'), ('D', 'D Schedule'), ('E', 'E Schedule'), ('F', 'F Schedule'), ('G', 'G Schedule'), ('H', 'H Schedule'), ('ms_exams', 'MS Exams'), ('us_exams', 'US Exams'), ('6th_A', '6th Grade A Schedule'), ('6th_B', '6th Grade B Schedule'), ('special', 'Other')], max_length=20),
        ),
        migrations.AlterField(
            model_name='scheduleoverride',
            name='school',
            field=models.CharField(choices=[('6', '6th Grade'), ('MS', 'Middle School'), ('US', 'Upper School')], default='MS', max_length=5),
        ),
    ]
