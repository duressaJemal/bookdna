from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from django.conf import settings
from django.utils import timezone

from .models import BetaApplication

def waitlist_view(request):
    message = None
    error = None

    if request.method == "POST":
        email = request.POST.get("email", "").strip()

        try:
            validate_email(email)
        except ValidationError:
            error = "Please enter a valid email address."
            return render(request, "waitlist/landing.html", {"message": message, "error": error})

        obj, created = BetaApplication.objects.get_or_create(
            email=email,
            defaults={"is_confirmed": False},
        )

        if created:
            confirmation_url = request.build_absolute_uri(
                f"/accounts/confirm-email/{obj.confirmation_token}/"
            )

            send_mail(
                subject="Book DNA: Confirm your application",
                message=(
                    "Hello fellow bookworm,\n\n"
                    "To confirm your email address for the Book DNA beta, "
                    f"please click here:\n\n{confirmation_url}\n\n"
                    "Thanks,\nBen"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
            )

            message = (
                "Please click the link in the confirmation email "
                "to confirm your application to the beta.\n\n"
                "We will be in touch soon!"
            )

        else:
            # Existing user
            if not obj.is_confirmed:
                message = "You already signed up! Please check your email for the confirmation link." # We can add resend functionality for unconfirmed users
            else:
                message = "You are already confirmed and on the waitlist. Thank you!"

     
    return render(
        request,
        "waitlist/landing.html",
        {
            "message": message, "error": error
        }
    )

def confirm_email_view(request, token):
    application = get_object_or_404(BetaApplication, confirmation_token=token)

    if not application.is_confirmed:
        application.is_confirmed = True
        application.confirmed_at = timezone.now()
        application.save()
    
    return render(request, "waitlist/confirmed.html")
    

