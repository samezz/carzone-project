from allauth.account.internal.userkit import filter_users_by_email
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter


class SocialAccountAdapter(DefaultSocialAccountAdapter):
    """
    If Facebook returns an email that already belongs to a Carzone user,
    connect the social account and log them in instead of showing the
    allauth signup form.
    """

    def pre_social_login(self, request, sociallogin):
        if sociallogin.is_existing:
            return
        if not sociallogin.email_addresses:
            return

        email = sociallogin.email_addresses[0].email
        users = filter_users_by_email(email)
        if len(users) == 1:
            sociallogin.connect(request, users[0])