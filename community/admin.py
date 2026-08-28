from django.contrib import admin
from .models import ForumCategory, ForumPost, ForumReply

# এই ক্লাসটি পোস্টের ভেতরে রিপ্লাই এডিট করার সুবিধা দেবে
class ReplyInline(admin.TabularInline):
    model = ForumReply
    extra = 0 # খালি ঘর না দেখানোর জন্য
    readonly_fields = ('author', 'created_at') # ইউজার আর সময় চেঞ্জ না করার জন্য
    can_delete = True # রিপ্লাই ডিলিট করার অপশন

@admin.register(ForumCategory)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(ForumPost)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'body')
    inlines = [ReplyInline] # পোস্টের পেজে রিপ্লাইগুলো দেখানোর জন্য

# আলাদা রিপ্লাই সেকশনও রাখা হলো, যাতে সব রিপ্লাই একসাথে দেখা যায়
@admin.register(ForumReply)
class ReplyAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'short_body', 'created_at')
    list_filter = ('author', 'created_at')
    search_fields = ('body',)
    
    def short_body(self, obj):
        return obj.body[:50] + '...' if len(obj.body) > 50 else obj.body
    short_body.short_description = 'Reply'