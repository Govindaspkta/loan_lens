import pandas as pd
from django.conf import settings
from rest_framework.response import Response
from rest_framework.views import APIView

from loans.rules import assess
from loans.serializers import ApplicantSerializer

DATA_DIR = settings.BASE_DIR / "data"


def average_rate(loan_type):
    rates = pd.read_csv(DATA_DIR / "bank_rates.csv")
    return round(rates[loan_type].mean(), 2)


class AssessView(APIView):

    def post(self, request):
        serializer = ApplicantSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)     
        applicant = dict(serializer.validated_data)

        if "interest_rate_pct" not in applicant:
            applicant["interest_rate_pct"] = average_rate(applicant["loan_type"])

        return Response(assess(applicant))


class StatsView(APIView):

    def get(self, request):
        path = DATA_DIR / "assessed.csv"
        if not path.exists():
            return Response({"error": "run: python -m scripts.run_assessment"}, status=404)

        df = pd.read_csv(path)
        df["approved"] = df["decision"] == "APPROVE"
        return Response({
            "total_applicants": len(df),
            "decisions": df["decision"].value_counts().to_dict(),
            "approval_rate_by_loan_type": df.groupby("loan_type")["approved"].mean().round(3).to_dict(),
            "average_foir": round(df["foir"].mean(), 3),
        })
