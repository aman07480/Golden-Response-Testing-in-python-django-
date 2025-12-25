# views.py
class UserProfileAPI(APIView):
    def get(self, request):
        return Response({
            "id": 1,
            "name": "Aman",
            "email": "aman@example.com",
            "is_active": True
        })
