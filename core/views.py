# # from django.shortcuts import render

# # Create your views here.
# from rest_framework import viewsets
# from .models import Customer, Console, GameSession
# from .serializers import CustomerSerializer, ConsoleSerializer, GameSessionSerializer

# class CustomerViewSet(viewsets.ModelViewSet):
#     queryset = Customer.objects.all()
#     serializer_class = CustomerSerializer

# class ConsoleViewSet(viewsets.ModelViewSet):
#     queryset = Console.objects.all()
#     serializer_class = ConsoleSerializer

# class GameSessionViewSet(viewsets.ModelViewSet):
#     queryset = GameSession.objects.all()
#     serializer_class = GameSessionSerializer



from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Customer, Console, GameSession
from .serializers import CustomerSerializer, ConsoleSerializer, GameSessionSerializer
from rest_framework.permissions import IsAdminUser

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [permissions.IsAuthenticated]  # staff must be approved (via auth)

class ConsoleViewSet(viewsets.ModelViewSet):
    queryset = Console.objects.all()
    serializer_class = ConsoleSerializer
    permission_classes = [permissions.IsAuthenticated]

class GameSessionViewSet(viewsets.ModelViewSet):
    queryset = GameSession.objects.all().order_by("-start_time")
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def end(self, request, pk=None):
        """
        Manual endpoint to end a session early: turns off plug and mark ended.
        """
        try:
            session = self.get_object()
        except:
            return Response({"error": "Session not found"}, status=status.HTTP_404_NOT_FOUND)

        if not session.active:
            return Response({"message": "Session already ended"}, status=status.HTTP_400_BAD_REQUEST)

        # turn off plug
        from .utils import smart_plug_switch
        plug_id = session.console.smart_plug_id
        if plug_id:
            try:
                smart_plug_switch(plug_id, on=False)
            except Exception:
                pass

        session.mark_ended()
        # award loyalty points (example: 1 point per full session)
        if session.customer:
            session.customer.loyalty_points += 1
            session.customer.save()

        return Response({"message": "Session ended"})
