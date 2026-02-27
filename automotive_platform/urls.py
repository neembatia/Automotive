from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from two_factor.urls import urlpatterns as tf_urls

# Import and patch the URL pattern
from allauth.account import urls as allauth_urls
import re

# Find and update the confirm_email pattern to accept = sign
for i, pattern in enumerate(allauth_urls.urlpatterns):
    if hasattr(pattern, 'name') and pattern.name == 'account_confirm_email':
        # Replace the pattern with one that accepts =
        from django.urls import re_path
        from allauth.account.views import confirm_email
        allauth_urls.urlpatterns[i] = re_path(
            r'^accounts/confirm-email/(?P<key>[-:\w= ]+)/$',
            confirm_email,
            name='account_confirm_email'
        )
        break

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    # re_path(
    #     r'^accounts/confirm-email/(?P<key>[-:\w= ]+)/$',
    #     confirm_email,
    #     name='account_confirm_email'
    # ),
    path('', include(tf_urls)),
    path('', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)