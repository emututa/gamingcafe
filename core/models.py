


# from django.db import models
# from django.conf import settings
# from django.utils import timezone
# from django.db.models.signals import post_save
# from django.dispatch import receiver
# import requests

# # ----------------- Your Existing Models -----------------
# class Customer(models.Model):
#     name = models.CharField(max_length=100)
#     loyalty_points = models.IntegerField(default=0)

#     def __str__(self):
#         return self.name


# class Console(models.Model):
#     name = models.CharField(max_length=50)
#     smart_plug_id = models.CharField(max_length=100, blank=True, null=True)

#     def __str__(self):
#         return self.name


# class GameSession(models.Model):
#     console = models.ForeignKey(Console, on_delete=models.CASCADE)
#     customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
#     staff = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     start_time = models.DateTimeField(auto_now_add=True)
#     duration_minutes = models.IntegerField()
#     active = models.BooleanField(default=True)
#     ended_at = models.DateTimeField(blank=True, null=True)

#     def __str__(self):
#         name = self.customer.name if self.customer else "Guest"
#         return f"{self.console} - {name}"

#     def end_time(self):
#         return self.start_time + timezone.timedelta(minutes=self.duration_minutes)

#     def mark_ended(self):
#         self.active = False
#         self.ended_at = timezone.now()
#         self.save()


# # ----------------- Staff / Notification Recipients -----------------
# class StaffEmail(models.Model):
#     """Store staff/admin emails for notifications"""
#     name = models.CharField(max_length=100, blank=True, null=True)
#     email = models.EmailField(unique=True)

#     def __str__(self):
#         return self.email


# # ----------------- Notification via MailerSend -----------------
# def send_email_notification(sender_email, subject, message, recipients):
#     """Send email via MailerSend API"""
#     api_token = settings.MAILERSEND_API_KEY

#     url = "https://api.mailersend.com/v1/email"
#     headers = {
#         "Authorization": f"Bearer {api_token}",
#         "Content-Type": "application/json"
#     }

#     payload = {
#         "from": {
#             "email": sender_email,
#             "name": settings.MAILERSEND_DEFAULT_FROM_NAME
#         },
#         "to": [{"email": email} for email in recipients],
#         "subject": subject,
#         "text": message
#     }

#     try:
#         response = requests.post(url, json=payload, headers=headers)
#         response.raise_for_status()
#         print("Email sent successfully:", response.json())
#     except requests.RequestException as e:
#         print("Email notification failed:", e)


# # ----------------- Signals -----------------
# @receiver(post_save, sender=GameSession)
# def notify_admin_on_start(sender, instance, created, **kwargs):
#     if created and instance.active:
#         recipients = StaffEmail.objects.values_list("email", flat=True)
#         recipient_emails = [email for email in recipients if email]

#         if recipient_emails:
#             subject = "New Game Session Started"
#             message = (
#                 f"Customer: {instance.customer.name if instance.customer else 'Guest'}\n"
#                 f"Console: {instance.console.name}\n"
#                 f"Staff: {instance.staff.username}\n"
#                 f"Start Time: {instance.start_time.strftime('%Y-%m-%d %H:%M')}\n"
#                 f"Duration: {instance.duration_minutes} minutes"
#             )
#             send_email_notification(
#                 settings.MAILERSEND_DEFAULT_FROM_EMAIL,
#                 subject,
#                 message,
#                 recipient_emails
#             )


# def notify_staff_on_end(session):
#     """Call this function when session ends"""
#     recipients = StaffEmail.objects.values_list("email", flat=True)
#     recipient_emails = [email for email in recipients if email]

#     if recipient_emails:
#         subject = f"Game Session Ended: {session.console.name}"
#         message = (
#             f"The session on console '{session.console.name}' has ended.\n"
#             f"Staff: {session.staff.username}\n"
#             f"Start Time: {session.start_time.strftime('%Y-%m-%d %H:%M')}\n"
#             f"Ended At: {session.ended_at.strftime('%Y-%m-%d %H:%M') if session.ended_at else 'N/A'}"
#         )
#         send_email_notification(
#             settings.MAILERSEND_DEFAULT_FROM_EMAIL,
#             subject,
#             message,
#             recipient_emails
#         )







from django.db import models
from django.conf import settings
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver
import requests

# ----------------- Your Existing Models -----------------
class Customer(models.Model):
    name = models.CharField(max_length=100)
    loyalty_points = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class Console(models.Model):
    name = models.CharField(max_length=50)
    smart_plug_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name


class GameSession(models.Model):
    console = models.ForeignKey(Console, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    staff = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    start_time = models.DateTimeField(auto_now_add=True)
    duration_minutes = models.IntegerField()
    active = models.BooleanField(default=True)
    ended_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        name = self.customer.name if self.customer else "Guest"
        return f"{self.console} - {name}"

    def end_time(self):
        return self.start_time + timezone.timedelta(minutes=self.duration_minutes)

    def mark_ended(self):
        self.active = False
        self.ended_at = timezone.now()
        self.save()
        # TODO: Add plug OFF command here


# ----------------- Staff / Notification Recipients -----------------
class StaffEmail(models.Model):
    """Store staff/admin emails for notifications"""
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email


# ----------------- Notification via MailerSend -----------------
def send_email_notification(sender_email, subject, message, recipients):
    """Send email via MailerSend API"""
    api_token = getattr(settings, "MAILERSEND_API_KEY", None)

    if not api_token:
        print("MailerSend API key not configured")
        return

    url = "https://api.mailersend.com/v1/email"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "from": {
            "email": settings.MAILERSEND_DEFAULT_FROM_EMAIL,
            "name": settings.MAILERSEND_DEFAULT_FROM_NAME
        },
        "to": [{"email": email} for email in recipients],
        "subject": subject,
        "text": message
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        print("Email sent successfully:", response.json())
    except requests.RequestException as e:
        print("Email notification failed:", e)


# ----------------- Signals -----------------
@receiver(post_save, sender=GameSession)
def notify_admin_on_start(sender, instance, created, **kwargs):
    if created and instance.active:
        recipients = StaffEmail.objects.values_list("email", flat=True)
        recipient_emails = [email for email in recipients if email]

        if recipient_emails:
            subject = "New Game Session Started"
            message = (
                f"Customer: {instance.customer.name if instance.customer else 'Guest'}\n"
                f"Console: {instance.console.name}\n"
                f"Staff: {instance.staff.username}\n"
                f"Start Time: {instance.start_time.strftime('%Y-%m-%d %H:%M')}\n"
                f"Duration: {instance.duration_minutes} minutes"
            )
            send_email_notification(
                settings.MAILERSEND_DEFAULT_FROM_EMAIL,
                subject,
                message,
                recipient_emails
            )


def notify_staff_on_end(session):
    """Call this function when session ends"""
    recipients = StaffEmail.objects.values_list("email", flat=True)
    recipient_emails = [email for email in recipients if email]

    if recipient_emails:
        subject = f"Game Session Ended: {session.console.name}"
        message = (
            f"The session on console '{session.console.name}' has ended.\n"
            f"Staff: {session.staff.username}\n"
            f"Start Time: {session.start_time.strftime('%Y-%m-%d %H:%M')}\n"
            f"Ended At: {session.ended_at.strftime('%Y-%m-%d %H:%M') if session.ended_at else 'N/A'}"
        )
        send_email_notification(
            settings.MAILERSEND_DEFAULT_FROM_EMAIL,
            subject,
            message,
            recipient_emails
        )


# ----------------- Tuya Plug Settings -----------------
class PlugSettings(models.Model):
    """Store the Tuya device credentials and IP"""
    device_id = models.CharField(max_length=255)
    local_key = models.CharField(max_length=255)
    device_ip = models.GenericIPAddressField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Plug {self.device_id} ({self.device_ip})"


# ----------------- Staff Verification -----------------
class StaffVerification(models.Model):
    """Tracks whether a staff is verified to control plugs"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_verified = models.BooleanField(default=False)
    verified_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {'Verified' if self.is_verified else 'Not Verified'}"
