from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import CustomToken_serializer

User = get_user_model()  # Uses your custom AUTH_USER_MODEL

class UserView(APIView):
    def post(self, request):
        new_user = User(
            username=request.data.get('username'),
            is_superuser=request.data.get('is_superuser', False)
        )
        new_user.set_password(request.data.get('password'))
        new_user.save()
        return Response("New User Created")


class UserLoginView(APIView):
    def post(self, request):
        user_data = CustomToken_serializer(data=request.data)
        if user_data.is_valid():
            return Response(user_data.validated_data)
        else:
            return Response(user_data.errors, status=400)

        
