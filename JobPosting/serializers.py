from rest_framework import serializers
from .models import JobPosting, UserProfile


class JobPostingSerializer(serializers.ModelSerializer):

    
    more_info = serializers.SerializerMethodField()

    class Meta:
        model = JobPosting
        # List only the fields everyone can see
        fields = ['id',
            'title',
            'description',
            'company',
            'location',
            'salary_range',
            'application_link',
            'more_info']

    def get_more_info(self, obj):
        request = self.context.get('request')
        user = request.user if request else None

        # Check if user is logged in AND their profile has is_premium set to True
        if user and user.is_authenticated:
            # We use getattr to safely check the related profile and the field
            user_profile = getattr(user, 'userprofile', None)
            if user_profile and getattr(user_profile, 'is_premium', False):
                return {
                    "company": obj.company,
                    "salary": obj.salary_range,
                    "link": obj.application_link
                }
                
        # Default return for non-premium or anonymous
        return {
            "company": "🔒 Premium Feature",
            "salary": "🔒 Premium Feature",
            "link": "🔒 Premium Feature"
        }
        

