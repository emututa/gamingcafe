# from rest_framework import serializers
# from .models import Customer, Console, GameSession

# class CustomerSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Customer
#         fields = '__all__'

# class ConsoleSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Console
#         fields = '__all__'

# class GameSessionSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = GameSession
#         fields = '__all__'



from rest_framework import serializers
from .models import Customer, Console, GameSession
from django.utils import timezone

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"
        read_only_fields = ("created_at", "loyalty_points")

class ConsoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Console
        fields = "__all__"

class GameSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameSession
        fields = "__all__"
        read_only_fields = ("start_time", "active", "ended_at")

    def create(self, validated_data):
        """
        If no customer provided, auto-create a default name like PlayerX_Console#Y.
        Also, trigger smart plug ON after creating the session.
        """
        console = validated_data["console"]
        customer = validated_data.get("customer", None)

        # create default customer if none
        if customer is None:
            # count existing auto players to produce sequential numbers
            next_number = Customer.objects.count() + 1
            customer = Customer.objects.create(
                name=f"Player{next_number}_Console#{console.id}"
            )
            validated_data["customer"] = customer

        session = super().create(validated_data)

        # Trigger smart plug ON (call helper)
        from .utils import smart_plug_switch
        if console.smart_plug_id:
            # best-effort: if this fails, session still created
            try:
                smart_plug_switch(console.smart_plug_id, on=True)
            except Exception:
                pass

        return session
