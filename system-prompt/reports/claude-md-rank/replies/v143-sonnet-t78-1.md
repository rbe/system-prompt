HTTP status code 409 means "Conflict": the request clashes with the current state of the target resource, so the server did not complete it. A typical case is an update based on an outdated version, where the client fetches the current version and sends the request again.

Basis: training knowledge of the HTTP standard, not checked here. Confidence: medium.
