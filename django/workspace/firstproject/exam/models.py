from django.db import models

class Question(models.Model):
    qid=models.AutoField(primary_key=True)
    que=models.CharField(max_length=400)
    option_a=models.CharField(max_length=200)
    option_b=models.CharField(max_length=200)
    option_c=models.CharField(max_length=200)
    option_d=models.CharField(max_length=200)
    answer=models.CharField(max_length=2)

    def __str__(self):
        return self.que
