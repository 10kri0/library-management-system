from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.utils import timezone
from .models import Book, IssueRecord
from .serializers import (
    BookSerializer,
    ChangePasswordSerializer,
    ExtendDueDateSerializer,
    IssueRecordSerializer,
)

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'author', 'category']

class IssueRecordViewSet(viewsets.ModelViewSet):
    queryset = IssueRecord.objects.select_related('book').all()
    serializer_class = IssueRecordSerializer

    def get_queryset(self):
        queryset = IssueRecord.objects.select_related('book').all().order_by('-issue_date')
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        return queryset

    def create(self, request, *args, **kwargs):
        book_id = request.data.get('book')
        if not book_id:
            return Response({'error': 'Please select a book'}, status=status.HTTP_400_BAD_REQUEST)
            
        try:
            with transaction.atomic():
                book = Book.objects.select_for_update().get(id=book_id)
                if book.quantity <= 0:
                    return Response({'error': 'Book out of stock'}, status=status.HTTP_400_BAD_REQUEST)

                serializer = self.get_serializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                issue_record = serializer.save(book=book)
                issue_record.refresh_from_db()

                book.quantity -= 1
                book.save(update_fields=['quantity'])

                headers = self.get_success_headers(serializer.data)
                return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
        except (Book.DoesNotExist, ValueError):
            return Response({'error': 'Invalid book selected'}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def return_book(self, request, pk=None):
        issue_record = self.get_object()
        if issue_record.status == 'Returned':
            return Response({'error': 'Book already returned'}, status=status.HTTP_400_BAD_REQUEST)
        
        issue_record.return_date = timezone.now().date()
        issue_record.status = 'Returned'
        issue_record.calculate_fine()
        issue_record.save()
        
        book = issue_record.book
        book.quantity += 1
        book.save()
        
        return Response(IssueRecordSerializer(issue_record).data)

    @action(detail=True, methods=['post'])
    def extend_due_date(self, request, pk=None):
        issue_record = self.get_object()
        if issue_record.status == 'Returned':
            return Response({'error': 'Returned books cannot be extended'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = ExtendDueDateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        new_due_date = serializer.validated_data['due_date']
        if new_due_date <= issue_record.due_date:
            return Response({'error': 'New due date must be after the current due date'}, status=status.HTTP_400_BAD_REQUEST)

        issue_record.due_date = new_due_date
        issue_record.save(update_fields=['due_date'])

        return Response(IssueRecordSerializer(issue_record).data)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        if not request.user.check_password(serializer.validated_data['current_password']):
            return Response({'error': 'Current password is incorrect'}, status=status.HTTP_400_BAD_REQUEST)

        request.user.set_password(serializer.validated_data['new_password'])
        request.user.save(update_fields=['password'])

        return Response({'message': 'Password changed successfully'})
