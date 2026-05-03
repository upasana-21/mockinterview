from django.contrib import admin
from .models import Role, Questions, Candidate, Score
# Register your models here.

admin.site.register(Role)
admin.site.register(Questions)
admin.site.register(Candidate)
admin.site.register(Score)

