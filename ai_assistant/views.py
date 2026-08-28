from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            
            # ডেমো এআই রিপ্লাই (পরে এখানে OpenAI এর কোড বসবে)
            if 'sop' in user_message.lower():
                reply = "I can help you draft an SOP! A great SOP has 3 parts: Your background, your academic goals, and why you chose this specific university. Would you like a template?"
            elif 'scholarship' in user_message.lower():
                reply = "You can find fully funded scholarships on our Scholarships page. I recommend filtering by your desired country and degree level. Let me know if you need specific help!"
            else:
                reply = "I am ZeroToScholar AI. I can help you with scholarship searches, SOP writing, and visa guidance. What would you like to know today?"
            
            return JsonResponse({'reply': reply})
        except Exception as e:
            return JsonResponse({'reply': 'Sorry, I could not process that.'}, status=400)
    
    return JsonResponse({'reply': 'Invalid request method.'}, status=405)