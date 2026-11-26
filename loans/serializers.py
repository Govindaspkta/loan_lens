from rest_framework import serializers

class ApplicantSerializer(serializers.Serializer):
    monthly_income = serializers.FloatField(min_value=1)
    existing_emi = serializers.FloatField(min_value=0, default=0)
    past_defaults = serializers.IntegerField(min_value=0, default=0)
    employment_type = serializers.ChoiceField(["salaried", "self_employed", "business"])
    loan_type = serializers.ChoiceField(["home", "vehicle", "personal"])
    loan_amount = serializers.FloatField(min_value=1)
    tenure_months = serializers.IntegerField(min_value=1, max_value=360)
    interest_rate_pct = serializers.FloatField(min_value=0, required=False)  