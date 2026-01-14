from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.models import Business
from agents.factory import build_dynamic_agent

class ChatAPIView(APIView):
    """
    API View to handle chat messages for a specific business.
    Reads 'X-Business-Key' from headers to identify the tenant.
    """
    def post(self, request):
        business_key = request.headers.get('X-Business-Key')
        if not business_key:
            return Response({"error": "X-Business-Key header is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            business = Business.objects.get(api_key=business_key)
        except Business.DoesNotExist:
            return Response({"error": "Invalid Business Key"}, status=status.HTTP_404_NOT_FOUND)

        user_message = request.data.get('message')
        if not user_message:
            return Response({"error": "Message is required"}, status=status.HTTP_400_BAD_REQUEST)

        # Build the dynamic agent for this business
        agent = build_dynamic_agent(business)

        # Execute the agent
        try:
            response = agent.run(user_message)
            return Response({"response": response}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
