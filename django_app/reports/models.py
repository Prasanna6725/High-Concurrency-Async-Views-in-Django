from django.db import models


class Report(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def as_dict(self):
        return {'id': self.id, 'title': self.title, 'content': self.content, 'created_at': self.created_at.isoformat()}
