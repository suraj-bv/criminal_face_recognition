# views.py (image upload, recognition)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .models import CriminalImage
from .serializers import CriminalImageSerializer
import face_recognition
import os

class UploadImageView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, *args, **kwargs):
        serializer = CriminalImageSerializer(data=request.data)
        if serializer.is_valid():
            image_instance = serializer.save()

            # Load uploaded image
            uploaded_image = face_recognition.load_image_file(image_instance.image.path)
            uploaded_encoding = face_recognition.face_encodings(uploaded_image)

            if not uploaded_encoding:
                return Response({"message": "No face detected!"}, status=400)

            # Save encoding in DB or compare here with existing
            # Example only: send success response
            return Response({"message": "Image processed successfully"})
        return Response(serializer.errors, status=400)
