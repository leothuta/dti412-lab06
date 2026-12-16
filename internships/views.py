from rest_framework import generics
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# GET: List all requests
# POST: Create a new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# GET: Retrieve one request
# PUT: Update the entire request
# PATCH: Update part of the request
# DELETE: Delete a request
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer