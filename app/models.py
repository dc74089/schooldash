import os

import requests
from django.db import models
from django.utils import timezone

# Create your models here.
schedules = (
    ("all", "Normal MTF"),
    ("wed", "Normal Wednesday"),
    ("thurs", "Normal Thursday"),
    ("early", "Early Dismissal"),
    ("amass", "AM Assembly"),
    ("pmass", "PM Assembly"),
    ("A", "A Schedule"),
    ("B", "B Schedule"),
    ("C", "C Schedule"),
    ("D", "D Schedule"),
    ("E", "E Schedule"),
    ("F", "F Schedule"),
    ("G", "G Schedule"),
    ("H", "H Schedule"),
    ("ms_exams", "MS Exams"),
    ("us_exams", "US Exams"),
    ("6th_A", "6th Grade A Schedule"),
    ("6th_B", "6th Grade B Schedule"),
    ("special", "Other"),
)


class FeatureFlag(models.Model):
    name = models.CharField(max_length=100)
    enabled = models.BooleanField(default=False)

    def __bool__(self):
        return self.enabled

    def __str__(self):
        return self.name


class BetaUser(models.Model):
    canvas_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    ai = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class ScheduleOverride(models.Model):
    date = models.DateField()
    schedule = models.CharField(max_length=20, choices=schedules)
    schedule_link = models.TextField(null=True, blank=True)
    school = models.CharField(max_length=5, null=False, blank=False, default="MS", choices=(("6", "6th Grade"), ("MS", "Middle School"), ("US", "Upper School")))

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.date}: {self.get_school_display()} @ {self.get_schedule_display()}"


class CanvasToken(models.Model):
    token = models.CharField(max_length=100)
    refresh_token = models.CharField(max_length=100)
    person_id = models.CharField(max_length=100)

    def refresh_and_delete(self):
        try:
            resp = requests.post("https://lhps.instructure.com/login/oauth2/token", {
                "grant_type": "refresh_token",
                "client_id": "75360000000000229",
                "client_secret": os.getenv("CANVAS_CLIENT_SECRET"),
                "redirect_uri": "https://dash.canora.us/canvas/oauth",
                "refresh_token": self.refresh_token
            })

            resp = resp.json()
            print(resp)

            requests.delete(
                'https://lhps.instructure.com/login/oauth2/token',
                headers={"Authorization": f"Bearer {resp['access_token']}"}
            )

        except KeyError:
            pass  # Token has already been deleted

        self.delete()

    def prune_other_tokens(self):
        # tq = CanvasToken.objects.filter(person_id=self.person_id).exclude(token=self.token)
        #
        # if tq.count() > 2:
        #     for tok in tq:
        #         tok.refresh_and_delete()

        return  # Disabled for now


class AiSummaryLog(models.Model):
    summary = models.TextField()
    generated = models.DateTimeField()
    expires = models.DateTimeField()
    person_id = models.CharField(max_length=100)
    context = models.TextField()

    def __str__(self):
        return f"{self.person_id} - {self.generated.astimezone(timezone.get_default_timezone())}"


class CountdownEvent(models.Model):
    name = models.CharField(max_length=100)
    time = models.DateTimeField(null=False, blank=False)
    all_grades = models.BooleanField(default=False)
    grade = models.IntegerField(null=True, blank=True)

    def user_string(self):
        days = (self.time - timezone.now()).days + 1
        if days == 0:
            return f"It's time for {self.name}!"
        elif days == 1:
            return f"1 day until {self.name}!"
        else:
            return f"{days} days until {self.name}!"

    def __str__(self):
        if self.all_grades:
            return f"{self.time.astimezone(timezone.get_default_timezone()).strftime('%Y-%m-%d')} - {self.name} (all grades)"
        else:
            return f"{self.time.astimezone(timezone.get_default_timezone()).strftime('%Y-%m-%d')} - {self.name} (grade {self.grade})"

    class Meta:
        ordering = ['-time']