from typing import TYPE_CHECKING, Type, TypeVar, cast

from rest_framework.viewsets import ViewSetMixin

from .schemas import BananasRouter

if TYPE_CHECKING:
    from .mixins import BananasAPI

__all__ = ["register"]


T = TypeVar("T", bound=ViewSetMixin)


def register(view: Type[T]) -> None:
    """
    Register the API view class in the bananas router.

    :param BananasAPI view:
    """
    meta = cast("BananasAPI", view).get_admin_meta()
    prefix = meta.basename.replace(".", "/")
    router.register(prefix, view, meta.basename)


def register_default(view: Type[T]) -> None:
    """
    Register a built-in API view class unless its basename is already taken.

    Lets projects override built-in views, e.g. ``bananas.login``, by
    registering their own view under the same basename before including
    ``bananas.admin.api.urls``.

    :param BananasAPI view:
    """
    meta = cast("BananasAPI", view).get_admin_meta()
    if not router.is_already_registered(meta.basename):
        register(view)


router = BananasRouter()
