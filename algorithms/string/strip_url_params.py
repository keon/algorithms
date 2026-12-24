"""
Strip URL Parameters

Remove duplicate query string parameters from a URL and optionally remove
specified parameters. The three entry points share the same filtering rules.

Reference: https://en.wikipedia.org/wiki/Query_string

Complexity:
    Time:  O(n) where n is the length of the URL
    Space: O(n)
"""

from __future__ import annotations

from urllib.parse import unquote_plus


def strip_url_params1(url: str, params_to_strip: list[str] | None = None) -> str:
    """Remove duplicate and specified URL parameters.

    Args:
        url: The URL string to process.
        params_to_strip: Optional list of parameter names to remove.

    Returns:
        The URL with duplicate and specified parameters removed.

    Examples:
        >>> strip_url_params1("www.saadbenn.com?a=1&b=2&a=2")
        'www.saadbenn.com?a=1&b=2'
    """
    return strip_url_params2(url, params_to_strip)


def strip_url_params2(url: str, param_to_strip: list[str] | None = None) -> str:
    """Remove duplicate and specified URL parameters using list operations.

    Args:
        url: The URL string to process.
        param_to_strip: Optional list of parameter names to remove.

    Returns:
        The URL with duplicate and specified parameters removed.

    Examples:
        >>> strip_url_params2("www.saadbenn.com?a=1&b=2&a=2")
        'www.saadbenn.com?a=1&b=2'
    """
    location, marker, fragment = url.partition("#")
    base, separator, query = location.partition("?")
    if not separator or not query:
        return url

    seen = set(param_to_strip or [])
    kept = []
    for field in query.split("&"):
        key = unquote_plus(field.partition("=")[0])
        if field and key not in seen:
            seen.add(key)
            kept.append(field)
    # Preserve the original escaping, blank values and URL fragment.
    suffix = "?" + "&".join(kept) if kept else ""
    return base + suffix + marker + fragment


def strip_url_params3(url: str, strip: list[str] | None = None) -> str:
    """Remove duplicate and specified URL parameters.

    Args:
        url: The URL string to process.
        strip: Optional list of parameter names to remove.

    Returns:
        The URL with duplicate and specified parameters removed.

    Examples:
        >>> strip_url_params3("www.saadbenn.com?a=1&b=2&a=2")
        'www.saadbenn.com?a=1&b=2'
    """
    return strip_url_params2(url, strip)
