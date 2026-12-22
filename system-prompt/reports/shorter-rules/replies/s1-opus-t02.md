The current stable Spring Boot version is UNKNOWN to me as of 15 December 2026. I have no web access in this conversation, and new versions appear often. A version string from memory could be outdated, and your build could still accept it without an error.

To get the exact string, open start.spring.io and select Gradle as the project type. Take the preselected Spring Boot version, which has no "SNAPSHOT", "M", or "RC" suffix. Click "Explore" and copy the version from the `org.springframework.boot` line in the `plugins` block of `build.gradle`.

If you are upgrading an existing project, read the release notes first when the major version changes. A major version can remove functions that your code uses.

Basis: training knowledge about start.spring.io and Spring Boot releases, unverified because I opened no source. Confidence: medium.
