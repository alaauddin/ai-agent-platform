from django.db import models
from pgvector.django import VectorField

class ToolDefinition(models.Model):
    name = models.CharField(max_length=100, unique=True)
    function_key = models.CharField(max_length=100, help_text="Maps to Python functions")
    description = models.TextField()

    def __str__(self):
        return self.name

class Business(models.Model):
    name = models.CharField(max_length=255)
    api_key = models.CharField(max_length=255, unique=True, help_text="Secret Business Key")
    system_prompt = models.TextField()
    temperature = models.FloatField(default=0.7)
    model_name = models.CharField(max_length=100, default="gpt-4")
    tools = models.ManyToManyField(ToolDefinition, blank=True)

    def __str__(self):
        return self.name

class KnowledgeDoc(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name='documents')
    content = models.TextField()
    embedding = VectorField(dimensions=1536)  # Default OpenAI embedding size

    def __str__(self):
        return f"Doc for {self.business.name}"
