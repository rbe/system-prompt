The current stable Spring Boot version is UNKNOWN to me, because I cannot access the web here to check it.

You can find it in the "Spring Boot" section of https://spring.io/projects/spring-boot. Copy the newest version that has no suffix such as `-SNAPSHOT`, `-M1`, or `-RC1`. Put it in this line of your `build.gradle`, in place of `UNKNOWN`:

```groovy
plugins {
    id 'org.springframework.boot' version 'UNKNOWN'
}
```

Basis: training knowledge for the page address and version suffixes; no web check. Confidence: medium.
