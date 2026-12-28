"""
Domain Name Extractor

Given a URL as a string, parse out just the domain name and return it.
Uses only the .split() built-in function without regex or urlparse.

Reference: https://en.wikipedia.org/wiki/Domain_name

Complexity:
    Time:  O(n) where n is the length of the URL
    Space: O(n)
"""

from __future__ import annotations


def _hostname(url: str) -> str:
    """Strip the scheme, userinfo, path, query, fragment, and port from a URL.

    Args:
        url: The full URL string.

    Returns:
        The host part of the URL.

    Examples:
        >>> _hostname("https://www.example.com:8080/index.html?q=1")
        'www.example.com'
    """
    if url.startswith("//"):
        host = url[2:]
    else:
        scheme_parts = url.split("://", 1)
        if len(scheme_parts) == 2 and not any(sep in scheme_parts[0] for sep in "/?#"):
            host = scheme_parts[1]
        else:
            host = url
    for separator in "/?#":
        host = host.split(separator, 1)[0]
    host = host.split("@")[-1]
    return host.split(":", 1)[0].rstrip(".")


def domain_name_1(url: str) -> str:
    """Extract the domain name from a URL by splitting on protocol and dots.

    Args:
        url: The full URL string.

    Returns:
        The domain name extracted from the URL.

    Examples:
        >>> domain_name_1("https://github.com/SaadBenn")
        'github'
    """
    labels = _hostname(url).split(".")
    if len(labels) > 2 and labels[0].lower() == "www":
        return labels[1]
    return labels[0]


def domain_name_2(url: str) -> str:
    """Extract the domain name from a URL using chained splits.

    Args:
        url: The full URL string.

    Returns:
        The domain name extracted from the URL.

    Examples:
        >>> domain_name_2("http://google.com")
        'google'
    """
    host = _hostname(url)
    if host.lower().startswith("www.") and host.count(".") > 1:
        host = host[len("www.") :]
    return host.split(".")[0]
