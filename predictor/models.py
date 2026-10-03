from django.db import models

class PredictionLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    seed_text = models.CharField(max_length=500)
    generated_text = models.TextField()
    temperature = models.FloatField()
    num_words = models.IntegerField()
    confidence_score = models.FloatField(default=0.0)
    latency_ms = models.FloatField(help_text="Time taken to predict in milliseconds")

    def __str__(self):
        return f"{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')} | Latency: {self.latency_ms:.1f}ms | Confidence: {self.confidence_score}%"

    class Meta:
        ordering = ['-timestamp']
