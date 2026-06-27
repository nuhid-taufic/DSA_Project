from django.urls import path
import views

urlpatterns = [
    # API endpoint to submit a patient DNA string for analysis against virus samples
    path('api/analyze-dna/', views.analyze_dna, name='analyze_dna'),
]
