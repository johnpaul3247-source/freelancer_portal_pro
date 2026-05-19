from django.shortcuts import redirect
from .models import Review
from bidding.models import Bid


def add_review(request, bid_id):

    if request.method == 'POST':

        bid = Bid.objects.get(id=bid_id)

        rating = request.POST.get('rating')

        comment = request.POST.get('comment')

        Review.objects.create(
            freelancer=bid.freelancer,
            client=request.user,
            job=bid.job,
            rating=rating,
            comment=comment
        )

    return redirect('/client-dashboard/')