from django.db import models

# Create your models here.
class Word(models.Model):
    id = models.AutoField(primary_key=True)
    eng_world=models.CharField(max_length=50, blank=True, null=True)
    trunscrip=models.CharField(max_length=50, blank=True, null=True)
    rus_world=models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed=False
        db_table='world'

    def __str__(self):
        return f'{self.eng_world} - {self.trunscrip} - {self.rus_world}'

    
class Text(models.Model):
    id =models.AutoField(primary_key=True)
    eng_word=models.CharField(max_length=100, blank=True, null=True)
    trunscrip=models.CharField(max_length=100, blank=True, null=True)
    rus_word=models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed=False
        db_table='text'
    
    def __str__(self):
        return f'{self.eng_word}-{self.trunscrip}-{self.rus_word}'    
    
class Gram(models.Model):
    title = models.CharField('тема', max_length=100)
    anons = models.CharField('анатация', max_length=200)
    full_text = models.TextField('само тело')
    date = models.DateTimeField('дата побликации')
    
    def __str__(self):
        return self.title
    
    def get_name(self):
        return f'/gram/{self.id}'
    
    class Meta:
        verbose_name = 'правило грамматики'
        verbose_name_plural = 'правила грамматики'
    
class Irregunlar(models.Model):
    id = models.AutoField(primary_key=True)
    infinitive=models.CharField(max_length=50, blank=True, null=True)
    past_simple=models.CharField(max_length=50, blank=True, null=True)
    past_participle=models.CharField(max_length=50, blank=True, null=True)
    rus=models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed=False
        db_table='irregunlar'

    def __str__(self):
        return f'{self.infinitive} - {self.past_simple} - {self.past_participle} - {self.rus}'
        
    
