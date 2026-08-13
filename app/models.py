from django.db import models

# Create your models here.
class Topic(models.Model):
    topic_name=models.CharField(max_length=100,primary_key=True)
    # topic_founder=models.CharField()# if you want to update the model give the default value as null and go gor it
    # otherwise you will get like this: 
    '''It is impossible to add a non-nullable field 'topic_founder' to topic without specifying a default. This is because the database needs something to populate existing rows.
    Please select a fix:
    1) Provide a one-off default now (will be set on all existing rows with a null value for this column)
    2) Quit and manually define a default value in models.py.'''
    
    #go for option 2 and then add some default value and then go for makemigrations and migrate.
    topic_founder=models.CharField(null=True)
    tpoic_date=models.DateField(null=True)
    #makemigrations
    ''' Migrations for 'app':
    app\migrations\0003_topic_tpoic_date.py
    + Add field tpoic_date to topic'''
        
    #migrate
    '''Operations to perform:
    Apply all migrations: admin, app, auth, contenttypes, sessions
    Running migrations:
    Applying app.0003_topic_tpoic_date... OK'''
    
    #want to create superuser go for: python manage.py createsuperuser
    #go for username
    #go for password
    #conform password
    #go for http://127.0.0.1:8000/admin after running the server