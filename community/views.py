import re
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import ForumCategory, ForumPost, ForumReply

# ভাষা চেক করার এবং ডেমো এআই রিপ্লাই দেওয়ার ফাংশন
def get_ai_reply(post_title, post_body):
    # বাংলা অক্ষর চেক করার জন্য Regex
    bengali_pattern = re.compile(r'[\u0980-\u09FF]')
    is_bengali = bool(bengali_pattern.search(post_title) or bengali_pattern.search(post_body))
    
    if is_bengali:
        # বাংলা প্রশ্নের জন্য উত্তর
        reply_text = f"আপনার প্রশ্নটি ('{post_title}') সম্পর্কে জিজ্ঞাসা করার জন্য ধন্যবাদ। সাধারণ স্কলারশিপের গাইডলাইন অনুযায়ী, নির্দিষ্ট যোগ্যতার মানদণ্ডের জন্য সরকারি বিশ্ববিদ্যালয়ের ওয়েবসাইট চেক করা অত্যন্ত গুরুত্বপূর্ণ। এছাড়া নিশ্চিত করুন যে আপনার IELTS/TOEFL স্কোর এবং CGPA ন্যূনতম প্রয়োজনীয়তা পূরণ করেছে কি না। আরও সাহায্যের প্রয়োজন হলে দয়া করে জিজ্ঞাসা করুন!"
    else:
        # ইংরেজি প্রশ্নের জন্য উত্তর
        reply_text = f"Thank you for your question about '{post_title}'. Based on general scholarship guidelines, it is highly recommended to check the official university website for specific eligibility criteria. Also, ensure your IELTS/TOEFL scores and CGPA meet the minimum requirements. If you need more help, please ask!"
        
    return reply_text

def category_list(request):
    categories = ForumCategory.objects.all()
    return render(request, 'community/category_list.html', {'categories': categories})

def post_list(request, cat_id):
    category = get_object_or_404(ForumCategory, id=cat_id)
    posts = ForumPost.objects.filter(category=category).order_by('-created_at')
    return render(request, 'community/post_list.html', {'category': category, 'posts': posts})

def post_detail(request, post_id):
    post = get_object_or_404(ForumPost, id=post_id)
    replies = ForumReply.objects.filter(post=post).order_by('created_at')
    
    if request.method == 'POST' and request.user.is_authenticated:
        body = request.POST.get('body')
        if body:
            ForumReply.objects.create(post=post, author=request.user, body=body)
            return redirect('post_detail', post_id=post.id)
            
    return render(request, 'community/post_detail.html', {'post': post, 'replies': replies})

@login_required
def create_post(request, cat_id):
    category = get_object_or_404(ForumCategory, id=cat_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        body = request.POST.get('body')
        if title and body:
            post = ForumPost.objects.create(category=category, author=request.user, title=title, body=body)
            
            # AI Auto-Reply Logic
            ai_reply_text = get_ai_reply(title, body)
            if ai_reply_text:
                ai_user, created = User.objects.get_or_create(username='ZeroToScholar_AI')
                ForumReply.objects.create(post=post, author=ai_user, body=ai_reply_text)
                
            return redirect('post_detail', post_id=post.id)
    return render(request, 'community/create_post.html', {'category': category})