from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg

from .models import Grade
from .serializers import GradeSerializer
from .permissions import IsTeacherOrReadOnly


class GradeViewSet(viewsets.ModelViewSet):

    serializer_class = GradeSerializer
    permission_classes = [IsTeacherOrReadOnly]

    def get_queryset(self):

        queryset = Grade.objects.select_related(
            "student__user",
            "subject"
        )

        if self.request.user.groups.filter(
            name="Teacher"
        ).exists():

            return queryset

        return queryset.filter(
            student__user=self.request.user
        )

    @action(detail=False, methods=['get'])
    def average(self, request):

        result = self.get_queryset().values(
            'subject__name'
        ).annotate(
            average=Avg('value')
        )

        return Response(result)