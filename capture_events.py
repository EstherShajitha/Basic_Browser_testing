from mitmproxy import http

def request(flow: http.HTTPFlow):
    print("\n==============================")
    print("URL:", flow.request.url)
    print("METHOD:", flow.request.method)
    print("HEADERS:", dict(flow.request.headers))
    print("RAW BODY (first 300 bytes):")
    print(flow.request.content[:300])
