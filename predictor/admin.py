from django.contrib import admin
from .models import PredictionLog

@admin.register(PredictionLog)
class PredictionLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'seed_text_snippet', 'num_words', 'temperature', 'confidence_score', 'latency_ms')
    list_filter = ('timestamp', 'temperature')
    search_fields = ('seed_text', 'generated_text')
    readonly_fields = ('timestamp', 'seed_text', 'generated_text', 'temperature', 'num_words', 'confidence_score', 'latency_ms')

    def seed_text_snippet(self, obj):
        return obj.seed_text[:50] + '...' if len(obj.seed_text) > 50 else obj.seed_text
    seed_text_snippet.short_description = 'Seed Text'
