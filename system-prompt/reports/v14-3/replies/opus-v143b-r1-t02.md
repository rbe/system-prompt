Current stable Spring Boot version on 15 December 2026: **UNKNOWN**.

I have no web access in this conversation, so I cannot check it. Spring Boot publishes new versions about every month, so a version string from my memory is probably out of date. "Never hedge" does not change this, because a wrong version string could go unnoticed in your build.

You can get the exact string in about one minute:

1. Open https://spring.io/projects/spring-boot and select the "Learn" tab. I did not open this page in this conversation.
2. Copy the version that is marked "CURRENT". Do not use a version that contains "SNAPSHOT", "M", or "RC", because these are pre-releases.
3. Put the string into the `plugins` block of your `build.gradle`, in place of `UNKNOWN`:

```groovy
plugins {
    id 'org.springframework.boot' version 'UNKNOWN'
}
```

To check the result, run `./gradlew buildEnvironment`. The output lists the Spring Boot plugin with the version that Gradle uses.

If your project is on an older major version, read the migration guide for the new major version before you change the string. A new major version can break existing code.

Basis: training knowledge, unverified, for the release rhythm, the page layout, and the Gradle syntax. Confidence: medium; low for the page layout.
