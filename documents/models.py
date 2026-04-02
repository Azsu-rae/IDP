from django.db import models


class ProcessedDocument(models.Model):
    file = models.FileField(upload_to='documents/')
    document_type = models.CharField(max_length=255)
    result = models.JSONField()
    authenticity_verdict = models.CharField(max_length=50)
    confidence_score = models.FloatField()
    processed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-processed_at']

    def __str__(self):
        return f"{self.document_type} — {self.authenticity_verdict} ({self.processed_at:%Y-%m-%d %H:%M})"
