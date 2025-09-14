# core/management/commands/end_sessions.py
from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import GameSession
from core.utils import smart_plug_switch

class Command(BaseCommand):
    help = "Ends sessions whose end_time has passed and turns off smart plugs."

    def handle(self, *args, **options):
        now = timezone.now()
        sessions = GameSession.objects.filter(active=True)
        ended = 0
        for s in sessions:
            if s.end_time() <= now:
                # turn off plug
                plug_id = s.console.smart_plug_id
                if plug_id:
                    try:
                        smart_plug_switch(plug_id, on=False)
                    except Exception as e:
                        self.stdout.write(f"Failed to switch off plug {plug_id}: {e}")
                # mark ended and award loyalty
                s.mark_ended()
                if s.customer:
                    s.customer.loyalty_points += 1
                    s.customer.save()
                ended += 1
        self.stdout.write(self.style.SUCCESS(f"Ended {ended} sessions."))
