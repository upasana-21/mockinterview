from django.db import models

# Create your models here.
class Role(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Questions(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    question_text = models.TextField()
    ideal_answer = models.TextField()
    keywords = models.TextField()

    def __str__(self):
        return self.question_text
    
class Candidate(models.Model):
    name = models.CharField(max_length=100)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    current_question = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
class Score(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    question = models.ForeignKey(Questions, on_delete=models.CASCADE)
    answer = models.TextField()
    score = models.FloatField()
