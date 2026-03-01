from django.db import models

class User(models.Model):
    username = models.TextField(max_length=100)
    password = models.TextField(max_length=100)
    role = models.CharField(max_length=50, choices=[
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    ])
    def __str__(self):
        return self.username

class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField()

class Task(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    description = models.TextField()
    deadline = models.DateTimeField()
    max_score = models.IntegerField()

class Submission(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    solution = models.TextField()
    submitted_at = models.DateTimeField()
    score = models.IntegerField()
    teacher_comments = models.TextField()