import hmac
import hashlib
from urllib.parse import urlencode, urlparse


def validate_launch(consumer_key, consumer_secret, params):
    oauth_signature = params.get("oauth_signature", "")
    params_copy = {k: v for k, v in params.items() if k != "oauth_signature"}
    sorted_params = sorted(params_copy.items())
    encoded_params = urlencode(sorted_params)
    method = "POST"
    url = params.get("launch_presentation_return_url", "https://example.com/lti")
    base_string = f"{method}&{urlparse(url).geturl()}&{encoded_params}"
    key = f"{consumer_secret}&"
    expected = hmac.new(key.encode(), base_string.encode(), hashlib.sha1).hexdigest()
    return hmac.compare_digest(oauth_signature, expected)
