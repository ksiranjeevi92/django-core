from django.shortcuts import render

all_posts = []

def get_date(posts):
    return posts['date']

# Create your views here.
def starting_page(request):
    sorted_post = sorted(all_posts,key=get_date)
    latest_post = sorted_post[-3:]

    return render(request, "blog/index.html", {
        "posts" : latest_post
    })

def posts(request):
    return render(request, "blog/all-posts.html", {
        "all_posts": all_posts
    })

def post_detail(request, slug):
    return render(request,"blog/post-details.html")