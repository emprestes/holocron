plugins {
    id("emprestes.modular.kotlin")
    id("emprestes.modular.spring-boot")
    id("org.springframework.boot") apply false
    id("io.spring.dependency-management") apply false
    id("com.diffplug.spotless") apply false
    kotlin("jvm") apply false
    kotlin("plugin.spring") apply false
}

allprojects {
    group = "io.github.emprestes.holocron"
    version = "0.1.0-SNAPSHOT"

    repositories {
        mavenCentral()
    }
}
