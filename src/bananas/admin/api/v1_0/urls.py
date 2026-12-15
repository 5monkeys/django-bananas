from django.urls import include, re_path

from bananas.admin.api import views
from bananas.admin.api.router import register_default, router

register_default(views.LoginAPI)
register_default(views.LogoutAPI)
register_default(views.MeAPI)
register_default(views.ChangePasswordAPI)
register_default(views.TranslationAPI)

schema_view = router.get_schema_view()

urlpatterns = [
    re_path(
        r"^schema(?P<format>\.json|\.yaml)$",
        schema_view.without_ui(cache_timeout=0),
        name="schema",
    ),
    re_path(
        r"^swagger$", schema_view.with_ui("swagger", cache_timeout=0), name="swagger"
    ),
    re_path(r"^$", schema_view.with_ui("redoc", cache_timeout=0), name="root"),
    re_path(r"^", include(router.urls)),
]
