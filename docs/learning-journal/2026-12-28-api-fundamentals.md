# API fundamentals learning journal — 2026-12-28

## Progress
Fundamentals exercise Q1–Q12 completed according to the conversation; Q8–Q12 detailed below. Earlier topics covered: REST methods, authentication, pagination, JSON and headers, response time, idempotency, status codes, exception flow. Completion is not mastery. No framework implementation or execution verified today.

## Q8 — Connection error
Code: GET with timeout=5; print A after GET; raise_for_status; ConnectionError prints B, Timeout prints C, finally D, after try E.
User: ConnectionError + B D E; response assigned with 503; continues; connection error means unreachable, timeout means delayed response.
Correction: B D E only; no response assignment when GET raises (assuming no previous binding); 503 is an actual HTTP response. ConnectTimeout and ReadTimeout distinguish connection and read phases. ConnectTimeout inherits both ConnectionError and Timeout, so handler ordering matters.
Recorded score 2.5/4.
Practical exercise: use http://127.0.0.1:1/users if no service is listening; catch ConnectionError as e and print type(e).__name__ and e. Actual output not supplied.

## Q9 — Timeout
GET timeout=5, A after GET, Timeout handler B, ConnectionError handler C, finally D, E afterward. Server connects but waits 10 seconds before sending data.
User: B D E; Timeout; no assignment; total request guaranteed within 5 seconds.
Correct: B D E; specifically ReadTimeout; no assignment; no total wall-clock deadline. A server sending chunks every 3 seconds may finish after 12 seconds without a read timeout. timeout=(3,5) sets connect and read timeouts separately.
Recorded score 2.5/4.

## Q10 — Retry
Three attempts, GET and raise_for_status, success prints Success and breaks; Timeout handler prints attempt number; after loop prints Completed. First two time out, third succeeds.
User: Attempt 1 failed, Attempt 2 failed, Success, Completed; 3 requests; all fail prints three failures; POST retry unsafe because it creates idempotency.
Correct: initial request plus two retries; all-fail case also prints Completed, exposing silent retry exhaustion. Raise on exhaustion. POST can duplicate transactions because it is generally non-idempotent; reuse the same idempotency key if supported by server. Do not blindly retry writes.
Recorded score 3/4.

## Q11 — Exception ordering
GET returns 500; raise_for_status before A; generic Exception handler B precedes HTTPError handler C; finally D; E afterward.
User: B D E; response not assigned; C not reached; switch handlers.
Correct: B D E; response assigned before raise_for_status raises; generic handler catches HTTPError; specific handler first yields C D E.
Recorded score 3/4.

## Q12 — Framework error handling
get_users calls GET, raise_for_status, returns response; catches RequestException, prints error, returns None. Caller asserts response.status_code == 200. Server returns 500.
User: raises exception; returns None; AssertionError; returning None hides cause; return e instead.
Correct: HTTPError raised and caught; returns None; AttributeError occurs accessing None.status_code before comparison. Returning e also returns an object rather than raising. Use bare raise inside except to preserve original exception and traceback.
Recorded score 3/5.
Framework design: do not automatically raise_for_status for all responses in a generic API client; negative tests must inspect expected 4xx/5xx responses. Propagate transport exceptions and assert expected HTTP status in test layer.

## Revision tracker
Recorded scores Q8–Q12: 14/21 (~67%, informal grading, not overall readiness).
High priority: transport vs HTTP errors; response assignment; read/connect timeout vs total duration; AttributeError vs AssertionError; returning vs raising exceptions.
Medium: retry exhaustion; idempotency terminology and duplicate prevention.
Review: specific-before-generic exception handlers; unhandled HTTPError with finally executes D but not E (earlier revision mistake).

## Next session
Begin Python + Behave API framework architecture, incrementally: folder structure, configuration, reusable API client, authentication, feature files, steps, response/schema validation, logging, test data, Allure, CI/CD, end-to-end workflows. Verify local branch and sync before editing. No application code changed in this journal commit.
