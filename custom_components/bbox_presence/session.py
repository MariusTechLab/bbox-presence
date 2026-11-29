"""HTTP session of the integration's own."""

from __future__ import annotations

from aiohttp import ClientSession, DummyCookieJar
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_create_clientsession


def bbox_session(hass: HomeAssistant, *, auto_cleanup: bool = True) -> ClientSession:
    """A session that stores no cookie.

    The Bbox login cookie is kept by BboxApi and sent in its own header. With
    Home Assistant's shared session, aiohttp would also store it in the shared
    cookie jar, and every other integration talking to the Bbox would send it.
    """
    return async_create_clientsession(hass, auto_cleanup=auto_cleanup, cookie_jar=DummyCookieJar())
