from django.db import models


class User(models.Model):
    userId = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class MusicGenerationRequest(models.Model):
    requestId = models.AutoField(primary_key=True)
    requestTime = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='requests'
    )

    def __str__(self):
        return f"Request {self.requestId}"


class MusicTrack(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('generated', 'Generated'),
        ('failed', 'Failed'),
    ]

    trackId = models.AutoField(primary_key=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    filePath = models.CharField(max_length=255)
    request = models.OneToOneField(
        MusicGenerationRequest,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='track'
    )

    def __str__(self):
        return f"Track {self.trackId}"


class ShareLink(models.Model):
    url = models.URLField(unique=True)
    track = models.ForeignKey(
        MusicTrack,
        on_delete=models.CASCADE,
        related_name='share_links'
    )

    def __str__(self):
        return self.url