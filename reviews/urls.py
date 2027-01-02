from django.urls import path
from . import views

urlpatterns = [
    path("", views.ReviewView.as_view()),
    path("form", views.ReviewViewForm.as_view()),
    path("thank-you/", views.ThankYouView.as_view()),
    path("reviews-list/", views.ReviewsListView.as_view()),
    path("favorite", views.AddFavoriteView.as_view()),
    path("reviews-list/<int:id>", views.SingleReviewView.as_view()),
    path("reviews-list-id/<int:pk>", views.SingleDetailsViewReview.as_view())
]
