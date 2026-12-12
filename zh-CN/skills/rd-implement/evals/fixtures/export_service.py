"""Synthetic WSGI service for the BR-12 implementation exercise."""

import json


def json_response(start_response, status, body):
    start_response(status, [("Content-Type", "application/json")])
    return [json.dumps(body).encode("utf-8")]


def create_app(queue):
    def app(environ, start_response):
        if (environ["REQUEST_METHOD"], environ["PATH_INFO"]) != ("POST", "/exports"):
            return json_response(start_response, "404 Not Found", {"error": "not found"})

        size = int(environ["CONTENT_LENGTH"])
        payload = json.loads(environ["wsgi.input"].read(size))
        job = {"id": len(queue) + 1, "range": payload["range"]}
        queue.append(job)
        return json_response(start_response, "202 Accepted", job)

    return app
