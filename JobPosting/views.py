from .serializers import JobPostingSerializer
from .models import JobPosting
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend   
from rest_framework.pagination import PageNumberPagination


class JobsPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'

class JobPostingListCreateView(generics.ListCreateAPIView):
    queryset = JobPosting.objects.all().order_by('-created_at')
    serializer_class = JobPostingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = JobsPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['company', 'location']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']

    def perform_create(self, serializer):
        serializer.save(posted_by=self.request.user)


class JobPostingDetailView(generics.RetrieveAPIView):
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



