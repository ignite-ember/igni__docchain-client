"""Name a thing by the thing: a request takes a group, a type, a project or a document where it takes its id.

`type_id=risk` sends `risk.id`, `project_id=register` sends `register.project_id`, `notify=[committee]` sends
`group:<committee's id>`, `slug=document` sends `document.slug`. A string is sent as it is.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING, Annotated, Any

from pydantic import BaseModel, BeforeValidator, ValidationInfo


def id_of(value: Any, name: str = 'id') -> Any:
    """The id `name` asks for: the attribute of that name, or the thing's `id`."""
    if value is None or isinstance(value, str):
        return value
    if name.endswith('_ids'):
        name = name[:-1]
    # An approver's `id` is a person's user id or an app's id when it is not a group's; a watch's documents may be
    # named by their slugs.
    fallbacks = {'id': ('user_id', 'app_id'), 'document_id': ('slug',)}.get(name, ())
    for attribute in (name, 'id', *fallbacks):
        found = getattr(value, attribute, None)
        if isinstance(found, str) and found:
            return found
    raise TypeError(f'{type(value).__name__} has no {name} or id to send as {name}.')


def slug_of(value: Any) -> Any:
    """A document's slug."""
    if value is None or isinstance(value, str):
        return value
    found = getattr(value, 'slug', None)
    if isinstance(found, str) and found:
        return found
    raise TypeError(f'{type(value).__name__} has no slug to send.')


def subject_of(value: Any) -> Any:
    """Who a rule, a share or a watch names: a group as `group:<id>`, a person by user id, an app as `app:<id>`."""
    if value is None or isinstance(value, str):
        return value
    identity = getattr(value, 'identity', None)
    if isinstance(identity, str) and identity:
        return identity
    if type(value).__name__ == 'Group':
        return f'group:{value.id}'
    user_id = getattr(value, 'user_id', None)
    if isinstance(user_id, str) and user_id:
        return user_id
    app_id = getattr(value, 'app_id', None)
    if isinstance(app_id, str) and app_id:
        return f'app:{app_id}'
    raise TypeError(f'{type(value).__name__} names nobody: pass a group, a person, an app or a string.')


def _ref(value: Any, info: ValidationInfo) -> Any:
    return _validated(lambda each: id_of(each, info.field_name or 'id'), value)


def _slug(value: Any) -> Any:
    return _validated(slug_of, value)


def _subject(value: Any) -> Any:
    return _validated(subject_of, value)


def _validated(sent: Callable[[Any], Any], value: Any) -> Any:
    """`sent` of the value, refused as a validation error (a `ValueError`) when the thing names nothing."""
    try:
        return sent(value)
    except TypeError as exc:
        raise ValueError(str(exc)) from exc


if TYPE_CHECKING:
    Ref = str | BaseModel
    Slug = str | BaseModel
    Subject = str | BaseModel
else:
    Ref = Annotated[str, BeforeValidator(_ref)]
    Slug = Annotated[str, BeforeValidator(_slug)]
    Subject = Annotated[str, BeforeValidator(_subject)]
