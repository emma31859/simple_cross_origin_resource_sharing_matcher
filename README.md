# simple_cross_origin_resource_sharing_matcher

A single function that answers the CORS question: does an
`Access-Control-Allow-Origin` header permit a given `Origin`?

```python
from simple_cross_origin_resource_sharing_matcher import match_origin

match_origin("https://app.example", "https://app.example")  # True
match_origin("https://app.example", "*")                    # True
match_origin("https://app.example", "*", credentials=True)  # False
match_origin("https://app.example", "https://other.example")  # False
```

## Why this exists

Browsers enforce CORS, but servers still need to decide what to send.
The decision looks trivial until you remember two rules from the Fetch
standard: the `*` wildcard is forbidden for credentialed requests, and
origins are compared as serialized strings, not as parsed URLs. A
server that lowercases the host or strips a default port will accept
requests the browser then rejects, which is worse than rejecting them
itself.

This library makes one deliberate trade-off: it does no URL
normalisation. `https://example.org`, `https://example.org/`, and
`https://example.org:443` are three different strings and only an exact
match is allowed. That is the conservative reading, and it is the one
the browser will agree with.

## The awkward edge

`Access-Control-Allow-Origin` may contain only a single origin or `*`.
It is not a list. If you have several allowed origins, echo the request
`Origin` when it is in your allow-list rather than sending a
space-separated header; this library will reject the list form, because
the browser would too.
