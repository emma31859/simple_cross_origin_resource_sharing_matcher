"""Core matching logic for the CORS Origin/ACAO pair.

We expose a single function, :func:`match_origin`, because the CORS
specification only asks one question of a server: given an ``Origin``
header and an ``Access-Control-Allow-Origin`` header, should the
request be allowed?  We deliberately keep the comparison string-based
and exact, because the spec does not define wildcard subdomain
matching or case-insensitive hostnames.  The only wildcard we honour
is the literal ``*``, and only when the request is not credentialed.
"""

__all__ = ["match_origin"]


def match_origin(origin: str, allow_origin: str, *, credentials: bool = False) -> bool:
    """Return ``True`` if *origin* is permitted by *allow_origin*.

    Parameters
    ----------
    origin:
        The value of the request's ``Origin`` header.  May be the empty
        string (some non-browser clients send no Origin).
    allow_origin:
        The value of the response's ``Access-Control-Allow-Origin``
        header.  May be ``*`` or a single origin string.  The CORS
        specification does not allow a list here; a server that needs
        multiple origins must echo the request Origin.
    credentials:
        Whether the request was made with credentials.  When ``True``
        the ``*`` wildcard is not allowed, because the Fetch standard
        forbids it for credentialed requests.

    The comparison is exact and case-sensitive, which matches how
    browsers compare the serialized origin.  We do not normalise
    trailing slashes or default ports; doing so would accept origins
    the browser would reject, and the browser is the authority here.
    """
    if allow_origin == "*":
        return not credentials
    return origin == allow_origin
