from django.db import models



class Profilesss(models.Model):  
    ProfileId = models.CharField(max_length=10)
    Names = models.CharField(max_length=100)
    Password = models.CharField(max_length=20)
    Email = models.EmailField()
    Profile_pic = models.CharField(max_length=4)

    def __str__(self):
        return f"{self.ProfileId}"

class Schools(models.Model):
    Elementary = models.CharField(max_length=100)
    Highschool = models.CharField(max_length=100)
    Senior_Highschool = models.CharField(max_length=100)
    Address = models.CharField(max_length=100)
    Year_graduate = models.CharField(max_length=4)

    def __str__(self):
        return f"{self.Elementary}"


class Achivements(models.Model):
    Name_Achivement = models.CharField(max_length=100)
    Event_Name = models.CharField(max_length=100)
    Event_Date = models.DateField(max_length=100)
    Significance = models.CharField(max_length=100)
    Event_Organizer = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Name_Achivement}"

class Department(models.Model):
    Department_Id = models.CharField(max_length=10)
    Department_Code = models.CharField(max_length=100)
    Department_Name = models.CharField(max_length=100)
    Department_Head = models.CharField(max_length=100)
    Class_Year = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.Department_Id}"

class Consideration(models.Model):
    Religion = models.CharField(max_length=100)
    Physical_Impairment = models.CharField(max_length=100)
    Mental_Impairment = models.CharField(max_length=100)
    Financial_Situation = models.CharField(max_length=100)
    Age = models.IntegerField()

    def __str__(self):
        return f"{self.Religion}"