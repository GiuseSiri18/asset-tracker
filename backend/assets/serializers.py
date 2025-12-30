from rest_framework import serializers
from .models import Asset

class AssetSerializer(serializers.ModelSerializer):
    """
    Serializer to map the Asset model into JSON format.
    """
    class Meta:
        model = Asset
        fields = '__all__' # Include all fields in the JSON response