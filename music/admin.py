from django.contrib import admin
from .models import User, MusicGenerationRequest, MusicTrack, ShareLink

admin.site.register(User)
admin.site.register(MusicGenerationRequest)
admin.site.register(MusicTrack)
admin.site.register(ShareLink)