HTTP status code 409 means "Conflict": the server could not complete the request because it conflicts with the current state of the target resource. A typical case is an update based on an outdated version of a record, which the client can often resolve by fetching the current version and sending the request again.

Basis: training knowledge of the HTTP standard, not checked here. Confidence: medium.
