


# from django.conf import settings
# from rest_framework import viewsets, status
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated

# from .models import Customer, Console, GameSession, StaffEmail, notify_staff_on_end, send_email_notification
# from .serializers import CustomerSerializer, ConsoleSerializer, GameSessionSerializer
# from .utils import smart_plug_switch


# # ----------------- Customer -----------------
# class CustomerViewSet(viewsets.ModelViewSet):
#     queryset = Customer.objects.all()
#     serializer_class = CustomerSerializer
#     permission_classes = [IsAuthenticated]


# # ----------------- Console -----------------
# class ConsoleViewSet(viewsets.ModelViewSet):
#     queryset = Console.objects.all()
#     serializer_class = ConsoleSerializer
#     permission_classes = [IsAuthenticated]

#     @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
#     def plug(self, request, pk=None):
#         """
#         Control the smart plug of a console.
#         Expected body: {"action": "on"} or {"action": "off"}
#         """
#         try:
#             console = self.get_object()
#         except Console.DoesNotExist:
#             return Response({"error": "Console not found"}, status=status.HTTP_404_NOT_FOUND)

#         action_type = request.data.get("action")
#         if action_type not in ["on", "off"]:
#             return Response({"error": "Invalid action"}, status=status.HTTP_400_BAD_REQUEST)

#         plug_id = console.smart_plug_id
#         if not plug_id:
#             return Response({"error": "Console has no smart plug configured"}, status=status.HTTP_400_BAD_REQUEST)

#         try:
#             smart_plug_switch(plug_id, on=(action_type == "on"))
#         except Exception as e:
#             return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

#         return Response({"message": f"Console {console.name} turned {action_type}"})


# # ----------------- Game Session -----------------
# class GameSessionViewSet(viewsets.ModelViewSet):
#     queryset = GameSession.objects.all().order_by("-start_time")
#     serializer_class = GameSessionSerializer
#     permission_classes = [IsAuthenticated]

#     @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
#     def start(self, request, pk=None):
#         """
#         Start a game session. If console has no smart plug, notify staff via email.
#         """
#         try:
#             console = Console.objects.get(pk=pk)
#         except Console.DoesNotExist:
#             return Response({"error": "Console not found"}, status=status.HTTP_404_NOT_FOUND)

#         # If no smart plug, email staff
#         if not console.smart_plug_id:
#             recipient_emails = [s.email for s in StaffEmail.objects.all()]
#             try:
#                 send_email_notification(
#                     sender_email=settings.MAILERSEND_DEFAULT_FROM_EMAIL,
#                     subject=f"⚠️ Smart Plug Missing on {console.name}",
#                     message=f"The console '{console.name}' has no smart plug connected. Please turn it on before playing.",
#                     recipients=recipient_emails,
#                 )
#             except Exception as e:
#                 print("⚠️ Could not send smart plug warning email:", e)

#             return Response({
#                 "warning": f"Console '{console.name}' has no smart plug. Staff have been notified."
#             }, status=status.HTTP_200_OK)

#         # Otherwise create a session
#         session = GameSession.objects.create(
#             console=console,
#             staff=request.user,
#             duration_minutes=60,
#             active=True
#         )
#         return Response({
#             "message": "Game session started successfully!",
#             "session_id": session.id
#         }, status=status.HTTP_201_CREATED)

#     @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
#     def end(self, request, pk=None):
#         """
#         End a session early: turns off plug, mark ended, and notify staff.
#         """
#         try:
#             session = self.get_object()
#         except GameSession.DoesNotExist:
#             return Response({"error": "Session not found"}, status=status.HTTP_404_NOT_FOUND)

#         if not session.active:
#             return Response({"message": "Session already ended"}, status=status.HTTP_400_BAD_REQUEST)

#         # turn off plug if available
#         plug_id = session.console.smart_plug_id
#         if plug_id:
#             try:
#                 smart_plug_switch(plug_id, on=False)
#             except Exception:
#                 pass

#         # mark session ended
#         session.mark_ended()

#         # add loyalty points
#         if session.customer:
#             session.customer.loyalty_points += 1
#             session.customer.save()

#         # notify staff
#         notify_staff_on_end(session)

#         return Response({"message": "Session ended and staff notified"})




# core/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .models import Customer, Console, GameSession, PlugSettings
from .serializers import CustomerSerializer, ConsoleSerializer, GameSessionSerializer
from .utils import send_telegram_notification

import threading
import time


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]


class ConsoleViewSet(viewsets.ModelViewSet):
    queryset = Console.objects.all()
    serializer_class = ConsoleSerializer
    permission_classes = [IsAuthenticated]


class GameSessionViewSet(viewsets.ModelViewSet):
    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def start_session(self, request, pk=None):
        """
        Staff sets a custom duration (minutes).
        Notifications:
          - At <duration>: stop & serve
          - At <duration+1>: final warning
          - At <duration+2>: shutdown console
        """
        console = self.get_object()
        duration = int(request.data.get("minutes", 3))  # default 3 mins

        plug = PlugSettings.objects.first()
        if not plug:
            return Response(
                {"error": "❌ Plug not configured. Ask admin to update plug info."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        def session_thread():
            # Staff-set time
            time.sleep(duration * 60)
            send_telegram_notification(
                f"⚠️ {console.name}: {duration} mins reached. Stop game and serve."
            )

            # +1 minute
            time.sleep(60)
            send_telegram_notification(
                f"⚠️ {console.name}: Final warning! 1 minute left."
            )

            # +2 minutes (shutdown)
            time.sleep(60)
            # TODO: Replace with actual Tuya off command
            # tuya_turn_off(plug.device_ip, plug.device_id, plug.local_key)
            send_telegram_notification(
                f"⏹️ {console.name}: Game ended. Console powered off automatically."
            )

        threading.Thread(target=session_thread, daemon=True).start()

        return Response(
            {
                "success": True,
                "message": f"Session started for {console.name} ({duration}+2 mins).",
            }
        )


# 🔧 Admin-only endpoint to update plug info
@api_view(["POST"])
@permission_classes([IsAdminUser])
def update_plug_info(request):
    data = request.data
    plug, _ = PlugSettings.objects.get_or_create(id=1)
    plug.device_id = data.get("device_id", plug.device_id)
    plug.local_key = data.get("local_key", plug.local_key)
    plug.device_ip = data.get("device_ip", plug.device_ip)
    plug.save()
    return Response({"success": True, "message": "Plug info updated."})
