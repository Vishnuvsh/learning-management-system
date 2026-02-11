from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title


class Level(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='levels')
    title = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.course.title} - {self.title}"
