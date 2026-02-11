from rest_framework import serializers
from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    product = serializers.PrimaryKeyRelatedField(read_only=True) 

    class Meta:
        model = Comment
        fields = ('id', 'user', 'product', 'text', 'created_at')