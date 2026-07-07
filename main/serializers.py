from rest_framework import serializers
from .models import Book



class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
        
        def validate_price(self, value):
            if value < 0:
                raise serializers.ValidationError("Narx manfiy bo'lolmaydi")
            return value

        def validate_pages(self, value):
            if value <= 0:
                raise serializers.ValidationError("Sahifalar soni 0 dan katta bo'lishi kerak")
            return value
        