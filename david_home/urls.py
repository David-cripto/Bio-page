from django.urls import include, path


urlpatterns = [
    path("", include("homepage.urls")),
]

handler404 = "homepage.views.not_found"
